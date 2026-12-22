# Custom scripts

`Custom scripts` is a type of plugin that allows defining custom scripts that are executed
at different lifecycle events of the resource. The scripts are executed in one time containers.
Depending on the deployment type, it can be either a docker container for docker-compose-based, or
Kubernetes Jobs for Helm-based deployments.

The following lifecycle events are supported:

- Creation;
- Update - change of plans or limits;
- Termination;
- Regular updates - executed once per hour, aka pull script;
- Change of resource options.

## Configure the scripts of an offering

An offering of type `Marketplace.Script` keeps its scripts and their settings in `secret_options`.

| Key | Required | Purpose |
| --- | -------- | ------- |
| `language` | yes | Name of the image the scripts run in, a key of the `DOCKER_IMAGES` setting |
| `environ` | no | Additional environment variables, a list of `{"name": ..., "value": ...}` objects |
| `create` | for creation orders | Script run when a resource is ordered |
| `update` | for update orders | Script run when the plan or the limits of a resource change |
| `terminate` | for termination orders | Script run when a resource is terminated |
| `pull` | no | Script run once per hour for every resource in state OK or Erred |
| `resource_options_handler` | no | Script run when the options of a resource change |

An order of a type whose script is missing is rejected with `Script is not defined.`
The termination script is named `terminate`, not `delete`.
A script may be at most 1 MB long.

### Choose the image with `language`

`language` is not the name of a programming language but a key of the `DOCKER_IMAGES` setting
in the *Custom Scripts* group of the configuration. Each entry names an image and the command
that runs the script:

```json
{
  "python": {"image": "python:3.12-alpine", "command": "python"},
  "shell": {"image": "alpine:3", "command": "sh"},
  "ansible": {"image": "alpine/ansible:2.18.6", "command": "ansible-playbook"}
}
```

These three are the built-in entries. An order whose `language` is not a key of `DOCKER_IMAGES` is
rejected with `Docker image is not allowed.` To use your own image, for example one that already
contains `kubectl` and `helm`, add an entry for it and use its key as `language`.

!!! warning
    `waldur.marketplace.script.dockerImages` in the Helm chart replaces the whole setting. List
    `python`, `shell` and `ansible` there as well if other offerings still use them.

The script is written to a file in the working directory `/work` and started as
`<command> <file>`. On Kubernetes, each script runs as a Job with a CPU request of 100m and a
memory request of 256Mi, limited to 500m CPU and 512Mi memory, and is stopped after the
configured job timeout.

### Set the scripts through the API

`secret_options` is read-only when an offering is created: scripts sent in the body of
`POST /api/marketplace-provider-offerings/` are not stored. Create the offering first, then set
the scripts with a second call:

```http
POST /api/marketplace-provider-offerings/{uuid}/update_integration/
```

```json
{
  "secret_options": {
    "language": "python",
    "environ": [
      {"name": "BASE_DOMAIN", "value": "apps.example.com"}
    ],
    "create": "import os\nprint(os.environ['RESOURCE_UUID'])\n",
    "update": "print('nothing to update')\n",
    "terminate": "print('removed')\n"
  }
}
```

The call merges `secret_options` key by key: keys that are not sent keep their value, so a single
script can be replaced without sending the others. A key that is sent replaces its old value as a
whole, so `environ` must always be sent as the complete list. A script cannot be removed through this call:
`null` and an empty string are both refused. To retire a script, replace it with one that does
nothing, such as `pass` for Python.

### Pass your own variables with `environ`

`environ` is a list of objects with `name` and `value`. A dictionary such as
`{"BASE_DOMAIN": "apps.example.com"}` is refused by the API with
`Expected a list of items but got type "dict".` Values are passed as strings.

A variable from `environ` replaces a built-in variable of the same name, except
`RESOURCE_OPTIONS` and `RESOURCE_OPTIONS_OLD`. Waldur sets no credentials for its own API: a
script that calls the Waldur API needs `WALDUR_API_URL` and `WALDUR_API_TOKEN`, or similar
variables, in `environ`.

!!! warning "Keep credentials out of the output"
    - What a script prints is shown to the users who ordered the resource: the output of an order,
      and the error message of a failed order or of a failed regular update. A token that a
      script prints, traces (`set -x`) or includes in an error message is readable by them.
    - `environ` and the scripts are stored unencrypted, and every user who can manage the
      offering's integration can read them.
    - Use a token of a dedicated user with only the permissions the scripts need, not one of a
      service provider owner, and replace it if it has ever appeared in an output.

!!! warning "Treat order data as untrusted input"
    `ATTRIBUTES`, `RESOURCE_NAME`, `RESOURCE_OPTIONS` and the other names and values come from the
    users who order or change the resource. Do not pass them to a shell or a template unquoted:
    check them against the pattern you expect, quote shell variables, and pass arguments to
    programs as a list rather than as one command string.

## Read order and resource data in a script

Waldur passes the data of the order or the resource as environment variables. Values that are
dictionaries or lists are JSON-encoded, all other values are strings.

| Variable | create, update, terminate | pull, resource_options_handler |
| -------- | ------------------------- | ------------------------------ |
| `ATTRIBUTES` | attributes of the order (JSON) | attributes of the resource (JSON) |
| `LIMITS` | limits of the order (JSON) | limits of the resource (JSON) |
| `CUSTOMER_UUID`, `CUSTOMER_NAME` | yes | yes |
| `PROJECT_UUID`, `PROJECT_NAME` | yes | yes |
| `OFFERING_UUID`, `OFFERING_NAME` | yes | yes |
| `PLAN_UUID`, `PLAN_NAME` | yes | yes |
| `PLAN_COMPONENT_AMOUNTS` | amount of each plan component (JSON) | same |
| `ORDER_UUID` | UUID of the order | generated, not an order |
| `CREATOR_EMAIL`, `CREATOR_USERNAME` | user who created the order | not set |
| `RESOURCE_UUID`, `RESOURCE_NAME` | yes | yes |
| `RESOURCE_BACKEND_ID` | yes | yes |
| `RESOURCE_BACKEND_METADATA` | JSON | JSON |
| `RESOURCE_ATTRIBUTES` | attributes of the resource (JSON) | not set |
| `RESOURCE_OPTIONS`, `RESOURCE_OPTIONS_OLD` | not set | new and previous options (JSON), `resource_options_handler` only |

The fields of the order form are not separate variables. They are all part of `ATTRIBUTES`, so a
form field `instance_name` is read like this:

```python
import json
import os

attributes = json.loads(os.environ["ATTRIBUTES"])
instance_name = attributes["instance_name"]
```

A variable is not set at all when the object it comes from does not exist, for example
`PLAN_UUID` for a resource without a plan. An empty field arrives as an empty string, a null
value as the string `None`, except in `RESOURCE_OPTIONS` and `RESOURCE_OPTIONS_OLD`, which hold
`null` when there are no options. Read optional values with `os.environ.get()`.

## Script output format

It is possible to control certain aspects of resource management with outputs of the custom scripts.
Below we list currently supported conventions and their impact.

Waldur reads the log of the container, which holds both standard output and standard error.
Only the **last line** of that log is interpreted. The order of lines between the two streams is
not kept: a line written to standard error just before the result can end up after it and be
read as the result. Write progress messages to standard output, before the result, and print
nothing to standard error in a script that succeeds:

```python
print("creating resource", flush=True)
# ... do the work ...
print(backend_id, flush=True)
```

A script that exits with a non-zero code fails the order. A failed creation, plan change or
termination also marks the resource as erred; a failed change of limits leaves the resource in
its state. The error message of the order holds only what the script wrote to standard error, so
write the reason for a failure there before exiting:

```python
import sys

print("quota exceeded on the backend", file=sys.stderr)
sys.exit(1)
```

### Creation script

You can set the backend_id of the created resource by passing a single string as the last
line of the output.

```python
# for python-based scripts
import uuid

UUID = uuid.uuid4()
print(UUID)
```

If you want to save additional metadata, then last line of output should consist of 2 space separated strings:

- ID of the created resource that will be saved as backend_id;
- Base64-encoded JSON object.

```python
# for python-based scripts
import base64
import json
import uuid

backend_id = str(uuid.uuid4())
metadata = {
    "backend_metadata": {"cpu": 1},
    "endpoints": [
        {"name": "Web interface", "url": "https://app-1.example.com"},
    ],
}
encoded = base64.b64encode(json.dumps(metadata).encode("utf-8")).decode("ascii")
print(f"{backend_id} {encoded}")
```

Only two keys of the object are used:

- `backend_metadata` - a dictionary stored as the backend metadata of the resource;
- `endpoints` - a list of `{"name": ..., "url": ...}` objects shown as access endpoints of the
  resource. An entry without `name` or `url` is skipped. When the service provider has a list of
  allowed domains, an endpoint whose domain is not in it is skipped too. A URL longer than
  200 characters or a name longer than 150 characters is not skipped: it fails the order, and
  the resource is marked as erred.

Other keys, such as `usages` or `report`, are ignored here; they belong to the regular updates
script.

The order fails if the last line has more than two words, for example a sentence such as
`Resource has been deployed.`, if it is blank, if the second word is not a base64-encoded JSON
object, or if the backend_id before it is `null`. A single word `null` is not refused: it is
stored as the backend_id. A script that prints nothing at all succeeds, and the resource is
created without a backend_id.

### Update and termination scripts

The output of these scripts is stored on the order but not interpreted. The order succeeds when
the script exits with code 0. A termination script should succeed when the resource is already
gone, so that a repeated termination does not leave the resource erred.

### Regular updates script

The script for regular updates allows to update usage information as well as provide updates of reporting.
In all cases the last line should include a base64-encoded string containing a dictionary with keywords:

- "usages" for usage reporting;
- "report" for updating resource report.

Unlike the creation script, the last line holds only the encoded object, without a backend_id.
If the last line is not a base64-encoded JSON object, or the script fails, the resource is marked as
erred. Usage can only be reported for a resource that has a plan: reporting `usages` for a
resource without one marks the resource as erred. Usage and report entries that fail validation,
such as an unknown component type, are only written to the Waldur log. Usage is accepted for a
resource in state OK, Updating, Terminating or Erred, so usage of a resource that erred after it
was activated is still recorded and billed; because the script itself succeeded, an erred resource
is then set back to OK. Usage of a resource that erred during creation, before it was activated, is
refused. Usage replaces the value already reported for the current billing period. A script that prints nothing changes neither
usage nor report.

Examples of Python-based scripts are:

```python
# for python-based scripts
import base64
import json

info = {
  "usages": [
    {
      "type": "cpu",
      "amount": 10
    },
  ]
}

info_json = json.dumps(info)

info_json_encoded = info_json.encode("utf-8")

print(base64.b64encode(info_json_encoded).decode("utf-8"))
```

```python
# for python-based scripts
import base64
import json

info = {
  "report": [
    {
      "header": "header",
      "body": "body"
    },
  ]
}

info_json = json.dumps(info)

info_json_encoded = info_json.encode("utf-8")

print(base64.b64encode(info_json_encoded).decode("utf-8"))
```

## Example scripts

!!! warning "Outdated examples"
    The scripts below were written for an earlier version of `waldur-api-client` and do not run
    against the current one, and the built-in images do not contain that package. Read them as an
    outline of the calls involved, not as scripts to copy. To run such a script, add an image
    with `waldur-api-client` installed to `DOCKER_IMAGES`.

Each of the scripts below require access to remote Waldur instance.
Waldur does not pass credentials to the scripts. Add them to `environ` of the offering with keys:

- `WALDUR_API_URL` - URL of remote Waldur API including `/api/` path, example: `http://localhost/api/`
- `WALDUR_API_TOKEN` - token for a remote user with only the permissions the script needs

### Script for resource creation

In the remote Waldur site, customer and offering should be pre-created for successful resource creation.
Please, add the necessary variables to the local offering's environment:

- `REMOTE_CUSTOMER_NAME` - name of the pre-created customer in the remote Waldur
- `REMOTE_OFFERING_UUID` - UUID of the remote offering for creation of the remote resource
- `REMOTE_PROJECT_NAME` - name of the remote project to be created
- `PI_EMAILS` - optional comma-separated list of emails receiving invitations to the project after creation of the remote resource
- `REMOTE_PROJECT_CREDIT_AMOUNT` - optional amount of credit applied to the remote project

```python
from os import environ
from time import sleep
import uuid
import json
from waldur_api_client import AuthenticatedClient
from waldur_api_client.api.customers import customers_list
from waldur_api_client.api.projects import projects_list, projects_create
from waldur_api_client.api.marketplace_provider_offerings import marketplace_provider_offerings_retrieve
from waldur_api_client.api.marketplace_resources import marketplace_resources_create
from waldur_api_client.api.marketplace_orders import marketplace_orders_retrieve,marketplace_orders_create, marketplace_orders_approve_by_provider
from waldur_api_client.api.marketplace_provider_resources import marketplace_provider_resources_retrieve
from waldur_api_client.api.project_credits import project_credits_list, project_credits_create
from waldur_api_client.api.roles import roles_list
from waldur_api_client.api.project_invitations import project_invitations_create
from waldur_api_client.models import ProjectCreditRequest, OrderCreateRequest, InvitationRequest, RequestTypes, OrderState
from waldur_api_client.api.user_invitations import user_invitations_create
from os import environ
from time import sleep


client = AuthenticatedClient(
    base_url=environ["WALDUR_API_URL"],
    token=environ["WALDUR_API_TOKEN"],
)

CUSTOMER_NAME = environ["REMOTE_CUSTOMER_NAME"]
OFFERING_UUID = environ["REMOTE_OFFERING_UUID"]
PROJECT_NAME = environ["REMOTE_PROJECT_NAME"]
PI_EMAILS = environ.get("PI_EMAILS")
RESOURCE_LIMITS = environ["LIMITS"]
PROJECT_CREDIT_AMOUNT = environ.get("REMOTE_PROJECT_CREDIT_AMOUNT")


def get_or_create_project():
    print(f"Listing customers with name_exact: {CUSTOMER_NAME}")
    existing_customers = customers_list.sync(client=client, name_exact=CUSTOMER_NAME)
    if not existing_customers:
        print(f"Customer with name {CUSTOMER_NAME} not found")
        exit(1)
    else:
        print(f"Customer with name {CUSTOMER_NAME} exists")
        customer = existing_customers[0]

    customer_uuid = customer.uuid

    print(f"Listing projects with name_exact: {PROJECT_NAME}")
    existing_projects = projects_list.sync(client=client, name_exact=PROJECT_NAME)
    if not existing_projects:
        print(f"Project with name {PROJECT_NAME} not found, creating it")
        return projects_create.sync(client=client, customer_uuid=customer_uuid, name=PROJECT_NAME)
    else:
        print(f"Project with name {PROJECT_NAME} exists")
        return existing_projects[0]


def get_or_create_project_credits():
    print(f"Listing project credits for project_uuid: {project_uuid}")
    project_credits = project_credits_list.sync(client=client, project_uuid=project_uuid)
    if not project_credits:
        print(f"Project credit for project_uuid {project_uuid} not found, creating it with amount {PROJECT_CREDIT_AMOUNT}")
        return project_credits_create.sync(
            client=client,
            body=ProjectCreditRequest(
                project=project_uuid,
                value=PROJECT_CREDIT_AMOUNT
            )
        )
    else:
        print(f"Project credit for project_uuid {project_uuid} exists")
        return project_credits[0]


def invite_PIs():
    print("Listing active roles")
    roles = roles_list.sync(client=client, is_active=True)
    print('Looking up role with name "PROJECT.MANAGER"')
    project_manager_role = next(role for role in roles if role.name == "PROJECT.MANAGER")
    project_manager_role_uuid = project_manager_role.uuid

    print("Inviting PIs")
    for pi_email in PI_EMAILS.split(","):
        if not pi_email:
            continue
        print(f"Creating project invitation for email: {pi_email}")
        user_invitations_create.sync(
            client=client,
            body=InvitationRequest(
                role=project_manager_role_uuid,
                scope=project_uuid,
                email=pi_email
            )
        )

def create_resource(resource_name):
    print(f"Fetching marketplace provider offerings with UUID: {OFFERING_UUID}")
    offering = marketplace_provider_offerings_retrieve.sync(client=client, uuid=OFFERING_UUID)
    print("Getting first plan UUID from offering")
    plan_uuid = offering.plans[0].uuid
    resource_attributes = {
        "name": resource_name,
    }
    resource_limits = json.loads(RESOURCE_LIMITS)

    print("Submitting order")
    order_request = OrderCreateRequest(
        offering=offering_url,
        project=project_url,
        plan=str(plan_uuid),
        attributes=resource_attributes,
        limits=resource_limits,
        type_=RequestTypes.CREATE,
        accepting_terms_of_service=True
    )

    # Submit order
    order = marketplace_orders_create.sync(client=client, body=order_request)
    print(f"Order created successfully. Order UUID: {order.uuid}")

    print("Fetching order")
    create_order_uuid = order.uuid
    resource_uuid = order.marketplace_resource_uuid
    order = marketplace_orders_retrieve.sync(client=client, uuid=create_order_uuid)

    print("Approving order")
    marketplace_orders_approve_by_provider.sync_detailed(client=client, uuid=order.uuid)
    order = marketplace_orders_retrieve.sync(client=client, uuid=create_order_uuid)

    max_retries = 10
    retry_count = 0
    print("Waiting for order to be done")
    while order.state != OrderState.DONE and retry_count < max_retries:
        print(f"Order state: {order.state}")
        order = marketplace_orders_retrieve.sync(client=client, uuid=order.uuid)
        sleep(5)
        retry_count += 1

    if order.state != OrderState.DONE:
        print(f"Order execution timed out, state is {order.state}")
        exit(1)

    print("Order is done")

    print(f"Fetching marketplace provider resource with UUID: {resource_uuid}")
    resource = marketplace_provider_resources_retrieve.sync(client=client, uuid=resource_uuid)

    print(f'Resource state is {resource.state}')
    return resource

unique_id = uuid.uuid4().hex
resource_name = f"portal-test-{unique_id}"

project = get_or_create_project()
project_uuid = project.uuid

if PROJECT_CREDIT_AMOUNT is not None:
    get_or_create_project_credits()

resource = create_resource(resource_name)

if PI_EMAILS is not None:
    invite_PIs()

print("Execution finished")

print(resource.uuid)
```

### Script for usage pull

This script periodically pulls usage data of the remote resource and saves it locally.

```python
from waldur_api_client import AuthenticatedClient
from waldur_api_client.api.marketplace_component_usages import marketplace_component_usages_list
from os import environ
import datetime
import base64
import json
from uuid import UUID

client = AuthenticatedClient(
    base_url=environ["WALDUR_API_URL"],
    token=environ["WALDUR_API_TOKEN"],
)
RESOURCE_UUID = UUID(environ["RESOURCE_BACKEND_ID"])

current_date = datetime.datetime.now()
month_start = datetime.datetime(day=1, month=current_date.month, year=current_date.year).date()

print(f"Fetching resource usages from {month_start.isoformat()}")
resource_usages = marketplace_component_usages_list.sync(
    client=client,
    resource_uuid=RESOURCE_UUID,
    date_after=month_start,
)

usages_data = []

for usage in resource_usages:
    usages_data.append(
        {
            "type": usage.type,
            "amount": usage.usage,
        }
    )

output = {
    "usages": usages_data,
}

output_json = json.dumps(output)
output_json_encoded = output_json.encode("utf-8")

print(base64.b64encode(output_json_encoded).decode("utf-8"))
```

### Script for resource termination

This script terminates the remote resource.

```python
from waldur_api_client import AuthenticatedClient
from waldur_api_client.api.marketplace_resources import marketplace_resources_terminate
from waldur_api_client.api.marketplace_orders import marketplace_orders_approve_by_provider, marketplace_orders_retrieve
from waldur_api_client.models import OrderState
from os import environ
from time import sleep
from uuid import UUID

# Initialize the client
client = AuthenticatedClient(
    base_url=environ["WALDUR_API_URL"],
    token=environ["WALDUR_API_TOKEN"],
)

# Get the resource UUID from environment
RESOURCE_UUID = UUID(environ["RESOURCE_BACKEND_ID"])

print('Creating resource termination order')

# Create termination order
order_uuid = marketplace_resources_terminate.sync(
    uuid=RESOURCE_UUID,
    client=client,
    body={}  # Empty body for termination request
)

print('Approving the order')
# Approve the order
marketplace_orders_approve_by_provider.sync_detailed(
    uuid=order_uuid,
    client=client
)

# Wait for order completion
max_retries = 10
retry_count = 0
print("Waiting for order to be done")
while retry_count < max_retries:
    order = marketplace_orders_retrieve.sync(
        uuid=order_uuid,
        client=client
    )
    print(f"Order state: {order.state}")
    if order.state == OrderState.DONE:
        break
    sleep(5)
    retry_count += 1

if retry_count >= max_retries:
    print(f"Order execution timed out, state is {order.state}")
    exit(1)
print('Order is done, resource is being terminated')
```
