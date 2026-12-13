# One site agent for a cluster sold as several offerings

A SLURM cluster is often sold as several offerings: one with a monthly limit, one with a
quarterly limit, one billed by usage, and so on. One
[Waldur site agent](../../admin-guide/providers/site-agent/index.md) serves all of them. This page
sets that up with the agent's configuration held in Waldur
(`configuration_source: waldur`), the offerings created from offering templates, and one token
for the agent.

It puts in order what the other pages describe one at a time:

- [Offering templates](../staff-users/offering-templates.md), for staff;
- [Create a site agent offering from a template](adding-an-offering.md#create-a-site-agent-offering-from-a-template);
- [Configure a site agent from Waldur](site-agent-configuration.md), for the token, the agent's
  file and what happens when the agent runs.

## The steps, and who does them

| Step | Who | In HomePort |
|------|-----|-------------|
| 1. [Templates](#1-staff-publish-a-template-per-kind-of-offering) | Staff | **Administration → Offerings → Offering templates** |
| 2. [Offerings](#2-the-provider-creates-the-offerings) | Service provider | The provider's offering list: **Add → Create from template** |
| 3. [Activate them](#3-activate-the-offerings) | Service provider or staff | The offering's **Activate** action |
| 4. [The agent's token](#4-one-token-for-the-agent) | Staff, or the service provider | **Integration → Credentials → Actions → Create agent token** |
| 5. [The agent's file](#5-generate-the-agents-file) | Organization owner of the provider | The provider's offering list: an offering's **Actions → Generate Site Agent Config** |
| 6. [Start the agent](#6-start-the-agent) | The agent host | |

Staff do step 1 once for every cluster of the portal. After that, the service provider does the
rest, except that one token for several offerings is made by staff (step 4).

## What stays on the agent host, and what Waldur holds

| In the agent's file | In Waldur |
|---------------------|-----------|
| How to reach Waldur: `waldur_api_url`, `verify_ssl` | The plugin for each role: order processing, membership sync, reporting, usernames |
| The token, `waldur_api_token` | The SLURM settings: `cluster_name`, account prefixes, QoS names, how the agent reaches SLURM |
| Which offerings: a `waldur_offering_uuid` per block, or the provider and a backend ID for all of them | Where the agent connects for events |
| The backend secrets Waldur lists for the offerings, such as an LDAP `bind_password` | The components, from the offering's **Accounting**: unit, unit factor, billing type, limit period |
| Settings of the agent process: `timezone`, `log_level`, `sentry_dsn` | The SLURM periodic usage policy |

Waldur never stores a secret. A file that reads its configuration from Waldur may hold only the
keys in the left column; any other key stops the agent with an error that names it.

## 1. Staff publish a template per kind of offering

A template holds everything that is the same on every cluster: the plugin for each role, the
SLURM settings common to the portal, the components and their billing, the plans, the plugin
options and the periodic usage policy. What differs per cluster is a **parameter**, which the
service provider fills in when creating an offering: the cluster name, how the agent reaches
SLURM, the broker it takes events from.

Make one template for each kind of offering, such as "monthly limit", "quarterly limit",
"lifetime limit" and "usage-based". The kinds differ in their components' limit periods and
billing types, and so in their periodic usage policy.

The quickest way to a first template is an offering that already works: in its actions, click
**Save as template**. Waldur turns the values that tie it to one cluster, such as the cluster name
and the account prefixes, into parameters. Then publish the template. See
[Offering templates](../staff-users/offering-templates.md) for writing a template by hand, its
parameters and its periodic usage policy.

## 2. The provider creates the offerings

For each offering:

1. Open the provider's offering list, click **Add**, then **Create from template**.
2. Choose the template, enter the offering's name and category.
3. Fill in the parameters. Give every offering of the cluster the same **cluster name**: it is the
   offering's backend ID and SLURM's `cluster_name`, and the agent's file can select the offerings
   by it in step 5.

    ![The Parameters step of a new offering from a template](../img/site-agent-several-parameters.png)

4. Keep the agent roles of the template.
5. Check the **Review** step: the parameters, the roles and the findings of Waldur's check of the
   offering, and, below the components and plans, the periodic usage policy the offering is
   created with.

    ![The Review step](../img/site-agent-several-review.png)

6. Click **Create**.

The offering is created as a draft, with its periodic usage policy.

Through the API this is `POST /api/marketplace-offering-templates/<template UUID>/create_offering/`
for each offering, with the same parameter values but the name.

## 3. Activate the offerings

A provider activates its own offerings when the portal allows it
(`ALLOW_SERVICE_PROVIDER_OFFERING_MANAGEMENT`). Otherwise staff activate them. Customers can order only an active
offering.

## 4. One token for the agent

The agent needs a token that may run it on every offering. There are three ways to get one:

- **One token for all of them (staff).** Staff create a dedicated agent user that manages the
  offerings, and one token for it: on one of the offerings, **Integration → Credentials →
  Actions → Create agent token**, choose **A new dedicated agent user (recommended)** and pick the
  other offerings under **Also serve these offerings**. See
  [A dedicated agent user](site-agent-configuration.md#a-dedicated-agent-user-staff). An offering
  created later is added to the token with **Add to another offering**, and the secret does not
  change.

    ![One token for five offerings: Also serve these offerings](../img/site-agent-several-token-offerings.png)

    The **Review** step lists every offering the token is restricted to:

    ![Review of a token for five offerings](../img/site-agent-several-token-review.png)
- **One token per offering (the provider).** **Create agent token** on each offering makes a
  token bound to that offering alone. A service provider cannot bind one token to several
  offerings. Each block of the agent's file then carries its own offering's token, so the file
  has one block per offering.
- **The provider's own token.** An organization owner's own API token works for every offering of
  the organization, but it can do everything the owner can, including changing the agent
  configuration. Prefer either of the above.

The token's secret is shown once. Keep it for step 5.

## 5. Generate the agent's file

1. In the provider's offering list, open the **Actions** of any site agent offering and click
   **Generate Site Agent Config**.
2. Under **Offerings**, pick **By backend ID**, **Is exactly** and enter the cluster name. Or pick
   **Choose offerings** and select them one by one.
3. Under **Configuration source**, choose **Read from Waldur**.
4. Enter the Waldur API URL as the agent reaches it, if it is not the portal's own. A service
   name such as `http://waldur-api:8080/api/`, for an agent next to Waldur in Docker or
   Kubernetes, is accepted.
5. Click **Generate Configuration** and download the file with **Download YAML**.

![Generate Site Agent Configuration for every offering of one cluster](../img/site-agent-several-generate-by-backend-id.png)

![The generated file](../img/site-agent-several-generated.png)

The dialog lists every site agent offering of the provider except archived ones, whether shared
and billable or not. The same file comes from the API:
`POST /api/marketplace-service-providers/<provider UUID>/generate_site_agent_config/` with
`backend_id`, as described in
[Generate the agent configuration file](site-agent-configuration.md#generate-the-agent-configuration-file).

The file has one block per offering, each with `configuration_source: waldur`. Fill in the token,
the same one in every block, and the secrets the header lists. Generating the file needs the
permission to read the provider's API secret code, which organization owners have.

The file can also be one block for the whole cluster. In place of `waldur_offering_uuid`, it names
the service provider and selects the offerings by backend ID:

```yaml
timezone: "UTC"
offerings:
  - name: "HPC cluster"
    configuration_source: waldur
    waldur_api_url: "https://waldur.example.com/api/"
    waldur_api_token: "<agent token>"
    waldur_service_provider_uuid: "<service provider UUID>"
    waldur_offering_backend_id: "<cluster name>"
```

An offering of the cluster created later is then served at the agent's next restart, without a
change to the file. This shape needs one token for all the offerings: with a token per offering,
keep a block per offering. See "Every offering of a cluster in one block" in the agent's
[configuration reference](../../admin-guide/providers/site-agent/docs/configuration.md).

## 6. Start the agent

Start the agent's services with the file. For each offering, the agent loads its configuration
from Waldur and logs it with the version Waldur served:

```text
Offering HPC monthly (<offering UUID>): configuration source waldur, version <hash>
```

An agent that cannot load an offering's configuration does not start. See
[Fix an agent that stops at startup](site-agent-configuration.md#fix-an-agent-that-stops-at-startup).

## Check on the agent host

What the site agent's administrator can check, in the order to check it:

| What | How | What to look for |
|------|-----|------------------|
| The file loads, and every offering is reachable with the token | `waldur_site_diagnostics -c /etc/waldur/waldur-site-agent-config.yaml` | No error for any offering, and for SLURM that `cluster_name` matches each offering's backend ID. Read the output, not only the exit status |
| SLURM knows the cluster | `sacctmgr list clusters` | The cluster name every offering was given in step 2. The agent refuses to start otherwise |
| The services run | `systemctl status 'waldur-agent-*'` | Every mode you run is `active (running)`, not restarting every 30 seconds |
| Each service is alive | `waldur_site_healthz --liveness-only --heartbeat-path /run/waldur-site-agent-<mode>/heartbeat` | Exit status 0 |
| Every offering was loaded from Waldur | `journalctl -u 'waldur-agent-*' \| grep 'configuration source waldur'` | One line per offering and service, with the version Waldur served |
| The agent runs the configuration Waldur serves now | `journalctl -u 'waldur-agent-*' \| grep 'restart needed'` | No such warning. A warning names what changed since the agent started: restart the services. The offering's **Agent configuration** card in HomePort shows the same as **Restart needed** |
| An order reaches SLURM | Order a resource on one offering, then `sacctmgr show assoc format=Account,ParentName,GrpTRESMins \| grep <allocation prefix>` | The allocation's account appears, under the project's account and with the offering's limits |

Compare the version in the log with the one Waldur serves now:

```bash
curl -s -H "Authorization: Token <agent token>" \
  https://waldur.example.com/api/marketplace-provider-offerings/<offering UUID>/site_agent_config/ \
  | jq -r .version
```

The agent's token may read this, so the check needs no other credentials. The agent's own
reference describes [its validation](../../admin-guide/providers/site-agent/docs/configuration.md#validation)
and [its services and logs](../../admin-guide/providers/site-agent/docs/deployment.md#service-management)
in full.

## Change the setup later

The agent reads its configuration when it starts. A change made in Waldur, to an offering's agent
configuration, its components or its periodic usage policy, takes effect after the agent's
services are restarted. The agent reports which version it runs, and warns when Waldur serves
another one, see
[Apply a change to the configuration](site-agent-configuration.md#apply-a-change-to-the-configuration).

- **A new offering on the cluster.** Create it from its template with the same cluster name, and
  add it to the agent's token. With one block for the cluster, restart the agent. With a block
  per offering, generate the file again or add the offering's block, then restart.
- **A change of the template.** It changes no offering created from it. Each offering's
  **Template differences** show where it differs from the template's latest version, see
  [Compare with the offering template](site-agent-configuration.md#compare-with-the-offering-template).
- **A new cluster.** Create its offerings from the same templates, with the new cluster's name.

## An agent that already runs with its own file

The offerings exist and the agent's file holds their whole configuration. Templates are not
needed to move it to Waldur:

1. Import the agent's file into each offering, see
   [From an existing agent configuration file](site-agent-configuration.md#from-an-existing-agent-configuration-file).
   The import also takes the components and the periodic usage policy, when you tick them.
2. Follow [Move an agent to the configuration from Waldur](site-agent-configuration.md#move-an-agent-to-the-configuration-from-waldur).

To set up the next cluster the same way, save each offering as a template.
