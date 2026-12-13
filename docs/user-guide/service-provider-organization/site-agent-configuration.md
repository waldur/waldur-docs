# Configure a site agent from Waldur

A [Waldur site agent](../../admin-guide/providers/site-agent/index.md) runs next to a provider's
backend, such as a SLURM cluster, and keeps it in sync with a **Waldur site agent** offering.
Waldur can hold the agent's configuration for that offering. The agent then loads it from Waldur
when it starts, and its local file keeps only what it needs to reach Waldur and its secrets.

This page is for the service provider. It covers what Waldur stores, how to set it or import it
from an existing file, how to check what the agent will load, how to generate the agent's file,
how to run the agent with it, and who may change it. The agent's own settings are described in its
[configuration reference](../../admin-guide/providers/site-agent/docs/configuration.md), in the
section "Configuration from Waldur".

## What Waldur stores for a site agent offering

Each site agent offering has an **agent configuration**. It holds:

| Part | What it decides |
|------|-----------------|
| `order_processing_backend`, `membership_sync_backend`, `reporting_backend` | Which agent plugin fills each role, such as `slurm` |
| `username_management_backend` | Which plugin creates usernames, such as `base` or `ldap` |
| `custom_backends` | Plugins of your own that Waldur does not know |
| `backend_settings` | The plugin settings, without secrets |
| `backend_components` | Extra per-component fields that only the agent reads, such as `unit_factor_reporting` |
| `event_settings` | Whether the agent takes events over STOMP, and where it connects for them |
| `agent_settings` | `resource_import_enabled`, `username_reconciliation_enabled`, `preserve_unmanaged_backend_users` and `omit_anomalous_usage_components` |

Waldur adds the rest of the agent's offering configuration from the offering itself:

- the offering's name;
- the components, from the offering's **Accounting** components: measured unit, unit factor,
  accounting type, label and limit;
- the SLURM periodic usage policy of the offering, if it has one, as `policy_settings`.

An offering whose configuration names no backend for any role gets SLURM for all three roles,
with SLURM's settings taken from the offering's plugin options or SLURM's defaults. When you set
the first role, the other two are set to SLURM as well, unless you turn them off in the same
change, and the SLURM settings the agent was already getting are saved with them, so the agent
keeps loading the same configuration. After that, a role you leave empty stays off: an agent that
does not report usage, for example, has its **Reporting** role off.

## What stays on the agent host

Waldur never stores secrets. These stay in the agent's local file:

- how the agent reaches Waldur: `waldur_api_url`, `waldur_offering_uuid`, `verify_ssl`, and the
  agent's credentials (`waldur_api_token`, or the three `oidc_*` settings);
- the plugin secrets, such as the LDAP `bind_password` of a SLURM offering;
- the settings at the top of the file, which belong to the agent process rather than to one
  offering: `timezone`, `log_level`, `sentry_dsn`, `global_proxy` and the others.

Waldur refuses a secret sent as part of the configuration. It also refuses any setting whose name
contains a word such as `password`, `token`, `secret` or `key`, for example `bind_password` or
`api_key`, unless an agent plugin declares it as an ordinary setting. Words are the parts of the
name between underscores, so `keycloak_url` is accepted.

## Set the agent configuration

### In the interface

1. Open the offering's **Edit** tab, then **Integration → Agent configuration**.
2. On the **Roles** tab, choose the plugin for each role, or **Off** for a role the agent should
   not fill. Click the pencil next to a role to change it.

    ![Roles of the agent configuration](../img/site-agent-config-roles.png)

    If the backend you choose needs settings that are not set yet, the same dialog asks for them,
    and they are saved with the backend.

3. Each backend in use has a tab of its own, named after it, such as **slurm**. It shows which
   roles use the backend and its settings from the plugin catalog. A backend used for several
   roles has one tab, so each setting is shown once. The settings are grouped:
    - **Required**: the agent cannot run without them;
    - groups the plugin catalog names for related settings, when it names any;
    - **Specific to** the backend: the backend's own settings;
    - **Common to all backends**: the agent's base settings, which every backend declares.

    A setting is listed in one group only: a required one is under **Required**.

    Type in **Search settings** to find a setting by its name or description. A setting left unset
    takes the default shown next to it.

    ![The settings of the slurm backend](../img/site-agent-config-backend-settings.png)

4. Set how the agent takes events on the **Events** tab and its behaviour on the **Agent** tab.
5. The **Advanced (JSON)** tab edits what the other tabs do not: your own plugins in
   **Custom backends**, `backend_settings` and `backend_components` as JSON, and
   **Edit roles and backend settings together**. A new backend may refuse the settings of the one
   it replaces: use that last one to change the backends and their settings in one save.

Each save is checked the same way as through the API, see
[What Waldur checks when you save](#what-waldur-checks-when-you-save).

Secrets never go here. Enter only settings without secrets: the agent takes its secrets from its
own file. See [Check what the agent loads](#check-what-the-agent-loads) for the secrets it needs.

### From an existing agent configuration file

An agent that already runs with its own file does not need its configuration typed in again.
Import the file instead:

1. Open **Integration → Agent configuration** and click **Import configuration**.
2. Upload the agent's YAML file, or paste it. Secrets in the file are not imported: they stay in
   the file on the agent host.
3. If the file configures several offerings, choose the one to import into this offering. The
   one whose `waldur_offering_uuid` is this offering is marked **Matches this offering**.
4. Review what the import changes. The wizard shows:
    - **Changes**: each setting with its current and imported value;
    - **Settings to fill in**: settings the file takes from environment variables on the agent
      host, such as `${CLUSTER_API_URL}`. Enter the value Waldur should hold and click
      **Check again**;
    - **Secrets left out** and **Ignored**: what the import does not take, such as how the
      agent reaches Waldur or `timezone`, which belong to the agent's file;
    - **Component differences**: component fields that differ between the file and the
      offering's **Accounting** components. Tick **Update the offering** for each one to take
      from the file. Changing a unit or unit factor changes how the limits and usage of existing
      resources are converted and billed;
    - **Periodic usage policy**: when the file has `policy_settings`, tick
      **Also create the periodic usage policy** (or **Also update**) to take them. A new
      policy needs its actions, chosen under **When the policy fires**.

    ![Reviewing an agent configuration file before importing it](../img/site-agent-config-import-review.png)

5. After you enter a value or change a choice, click **Check again**: **Import** is enabled once
   the preview reflects them.
6. Click **Import**. The configuration, the chosen component fields and the policy are saved
   together, or not at all.

The import checks and saves the configuration as any other change does, so it needs the same
permissions. Updating components and the policy needs the permissions to change them as well.

Through the API, send the file to
`POST /api/marketplace-provider-offerings/<offering UUID>/import_agent_configuration/` as
`{"configuration": "<YAML text>"}`. The request is a dry run by default and returns the same
preview; add `"dry_run": false` to save. `values`, `apply_components`, `apply_policy` and
`policy_actions` carry the choices above.

### Through the API

#### Find the current configuration

The provider offering shows it in its `agent_configuration` field:

```bash
curl -H "Authorization: Token <your token>" \
  https://waldur.example.com/api/marketplace-provider-offerings/<offering UUID>/
```

Only users who may update the offering's integration see this field.

#### Change the configuration

Send the whole configuration to the offering's `update_integration` action. A write replaces the
whole agent configuration, so start from the current one and change what you need. Leave out a
part to clear it.

```bash
curl -X POST -H "Authorization: Token <your token>" -H "Content-Type: application/json" \
  https://waldur.example.com/api/marketplace-provider-offerings/<offering UUID>/update_integration/ \
  -d @agent-configuration.json
```

An example `agent-configuration.json` for a SLURM cluster with LDAP project groups:

```json
{
  "agent_configuration": {
    "order_processing_backend": "slurm",
    "membership_sync_backend": "slurm",
    "reporting_backend": "slurm",
    "backend_settings": {
      "default_account": "root",
      "customer_prefix": "hpc_",
      "project_prefix": "hpc_",
      "allocation_prefix": "hpc_",
      "ldap": {
        "uri": "ldaps://ldap.example.com",
        "bind_dn": "cn=site-agent,dc=example,dc=com",
        "base_dn": "dc=example,dc=com"
      }
    },
    "event_settings": {
      "stomp_enabled": true
    },
    "agent_settings": {
      "resource_import_enabled": false
    }
  }
}
```

The LDAP `bind_password` is not in it: it goes into the agent's local file.

You can also send `agent_configuration` when you create an offering through the API, and it is
part of an offering export and import. The same checks apply on every path.

Waldur records each change in the offering's history, with who made it and when
(`GET /api/marketplace-provider-offerings/<offering UUID>/history/`). The history does not show
the configuration itself.

### What Waldur checks when you save

Waldur knows the agent's plugins from a list that the site agent publishes and Waldur ships with:
which roles each plugin can fill, which settings it accepts, and which of them are secret. Waldur
validates the configuration against that list, the plugin catalogue. A save is refused with an
error that names the setting when:

- a role names a backend that is not in the catalogue. Add your own plugin's name to
  `custom_backends` to use it; Waldur does not check the settings of a custom backend;
- a backend cannot fill the role it is set for;
- `backend_settings` do not match the settings schema of the backends in use;
- the configuration has an unknown key, or a value of the wrong type;
- a setting is a secret, or is named like one;
- `backend_components` names a component the offering does not have. When you rename or remove
  a component, Waldur moves or removes its entry for you;
- `backend_components` sets a field that belongs to the offering component, such as
  `measured_unit`, `unit_factor` or `limit`. Set those on the component in **Accounting**;
- the offering is not a site agent offering;
- the change needs a permission you do not have. See
  [Who can change the agent configuration](#who-can-change-the-agent-configuration).

## Check what the agent loads

Click **What the agent loads** in the header of **Integration → Agent configuration**. The dialog
shows the configuration's `version`, the API endpoint the agent loads it from, and the secrets
the agent's own file must hold. **Generate configuration file** opens the
[file generator](#generate-the-agent-configuration-file) with this offering selected.

![What the agent loads for an offering with an LDAP block](../img/site-agent-config-agent-loads.png)

Each secret is listed with the backend that reads it and when it is needed:

- **Required**: always.
- **Required once its block is set**: only when the block that holds it, such as `ldap`, is
  configured.
- **Optional**: the agent runs without it.

A secret whose block the offering does not configure is not listed: the agent does not need it,
and an agent that reads its configuration from Waldur refuses it. It is listed once you configure
the block.

## Check the offering

Some mistakes pass every save but still stop the agent from working, such as a SLURM component
that is not a TRES name, or a plan that prices only some components. To find them, open
**Integration → Credentials** and click **Actions → Check configuration**. The checks cover:

- that SLURM components are TRES names;
- that the offering's backend ID equals SLURM's `cluster_name`;
- that every backend has its required settings;
- that every active plan prices every component;
- for DWDI compute reporting, that there is a node component, and that a node component SLURM
  limits and DWDI reports sets `unit_factor_reporting`.

![Configuration checks of a SLURM offering](../img/site-agent-config-checks.png)

Errors are listed first. Click **Check again** after you fix one. Through the API the checks are
`GET /api/marketplace-provider-offerings/<offering UUID>/check_configuration/`.

## Compare with the offering template

An offering created from an [offering template](../staff-users/offering-templates.md) shows
**Template differences** in the header of **Integration → Agent configuration**. It lists where the
offering differs from the template: under **Changed since it was created**, from the version it
was created from, and under **Different from the latest version**, from the template's current
version. Only what the template sets is compared. The latest version is shown only while the
template is published.

Through the API the comparison is
`GET /api/marketplace-provider-offerings/<offering UUID>/template_diff/`.

## Generate the agent configuration file

Waldur writes the agent's YAML file for you. The file has no secrets: you fill those in on the
agent host.

To generate the file:

1. Open the offering's **Edit** tab, then **Integration → Credentials**, and click
   **Actions → Generate Site Agent Config**. **What the agent loads → Generate configuration file**
   opens the same dialog.
2. Under **Configuration source**, choose what the file holds:
    - **Read from Waldur** (`configuration_source: waldur`): only how to reach Waldur and the
      secrets. The agent reads the rest from Waldur when it starts, so a change made in Waldur
      needs only a restart of the agent. It needs `waldur-site-agent` 1.0.8-rc.16 or later: an
      older agent ignores `configuration_source` without a warning.
    - **Everything in the file** (`configuration_source: local`): the whole configuration. A
      change made in Waldur reaches the agent only when you generate the file again, replace it
      on the agent host and restart the agent. Only this choice offers the SLURM periodic usage
      policy, as Waldur always serves it to an agent that reads from Waldur.
3. Optionally, set the Waldur API URL the agent should use and its time zone.

    ![Generate Site Agent Configuration with Read from Waldur selected](../img/site-agent-config-generate-waldur.png)

4. Click **Generate Configuration**. Copy the result or click **Download YAML**.

    ![The generated file](../img/site-agent-config-generate-preview.png)

To generate one file for several offerings, use **Generate Site Agent Config** in the actions
of the offering list under **Marketplace → Offerings**. Under **Choose offerings**, either select
the offerings, or pick **By backend ID** and enter a backend ID that each offering's backend ID
**Is exactly** or **Starts with**, such as every offering of one cluster. Archived offerings are
left out of a match by backend ID.

### What the file holds

With **Read from Waldur**, the file for a SLURM offering with an LDAP block looks like this:

```yaml
# Waldur Site Agent Configuration
# ...
# IMPORTANT - SECRETS TO CONFIGURE:
#   - waldur_api_token: a site agent token bound to the offering
#     (offering -> Integration -> Credentials -> Actions ->
#     Create agent token), not your own API token. A personal
#     access token needs waldur-site-agent 1.0.8-rc.13 or later.
# ...
# configuration_source: waldur - the agent reads each offering's
# roles, settings and components from Waldur when it starts, so
# this file holds only how to reach Waldur and the secrets. ...
#
# BACKEND SECRETS TO CONFIGURE (kept on the agent host only):
#   - HPC Cluster Access: backend_settings.ldap.bind_password (slurm, required if its block is set)
#
sentry_dsn: ''
timezone: UTC
offerings:
- name: HPC Cluster Access
  configuration_source: waldur
  waldur_api_url: https://waldur.example.com/api/
  waldur_api_token: ''  # SECRET: Site agent token of the offering (offering -> Integration -> Credentials -> Actions -> Create agent token); needs waldur-site-agent 1.0.8-rc.13 or later
  waldur_offering_uuid: '<offering UUID>'
  backend_settings:
    ldap:
      bind_password: ''  # SECRET: slurm, required if its block is set
```

The agent's token and each secret it needs get an empty value marked with a `# SECRET:` comment.
Fill them in on the agent host. Use a token made for the agent, as described under
**Choose a token for the agent** below, not your own API token. A secret gets a placeholder only when its block is configured, and an
optional one gets none. The header lists the secrets to fill in under
**BACKEND SECRETS TO CONFIGURE**. A secret whose block the offering does not configure is left out
of the file altogether, as on [What the agent loads](#check-what-the-agent-loads).

With **Everything in the file**, a SLURM offering's `backend_settings` also get:

- `cluster_name`, set to the offering's backend ID when the configuration does not set it. The
  two name the same cluster;
- a `periodic_limits` block with `enabled: true` and the policy's `limit_type`, when the offering
  has a SLURM periodic usage policy. The agent applies periodic limits only when this block is
  enabled. A `periodic_limits` block in the offering's own configuration is kept as set.

An agent that reads from Waldur gets the same settings, as Waldur serves them. Settings the
configuration leaves unset are written out with the plugins' defaults, so the file shows what
runs.

Generating the file needs the permission to read the service provider's API secret code. Waldur
checks it on the provider's organization, so by default only organization owners and staff can
generate the file. Offering managers and service provider managers see the action, but Waldur
refuses it.

Through the API the action is
`POST /api/marketplace-service-providers/<provider UUID>/generate_site_agent_config/` with
`{"offering_uuids": ["<offering UUID>"]}`. Add `"configuration_source": "waldur"` for the file
that reads its configuration from Waldur; `local` is the default. There, `"secret_format": "env"`
writes each secret as a `${VARIABLE}` reference to fill in with a tool such as `envsubst`. The
agent does not expand the variables itself. The same body sent to
`POST /api/marketplace-service-providers/<provider UUID>/site_agent_config_secrets/` lists the
secrets as data. Instead of `offering_uuids`, both take `backend_id` or `backend_id_startswith`
to select the offerings by backend ID.

### Load the configuration of several offerings

`GET /api/marketplace-service-providers/<provider UUID>/site_agent_config/` returns, for each
site agent offering of the provider, what that offering's own `site_agent_config` returns, with
its `offering_uuid` and `offering_name`. Select the offerings with `backend_id` (exact),
`backend_id_startswith` (prefix, such as every offering of one cluster) or `offering_uuid`, which
may be repeated. Without a filter, every site agent offering is returned. Archived offerings are
left out of a match by backend ID.

```bash
curl -H "Authorization: Token <agent token>" \
  "https://waldur.example.com/api/marketplace-service-providers/<provider UUID>/site_agent_config/?backend_id_startswith=cluster-"
```

Anyone who may generate the provider's configuration file gets every offering. Anyone else, such as a
site agent whose token is bound to some of the offerings, gets only those whose own
configuration they may read.

A site agent uses this endpoint for a block that stands for every offering of a cluster, with
`waldur_offering_backend_id` or `waldur_offering_backend_id_startswith` in place of
`waldur_offering_uuid`. See "Every offering of a cluster in one block" in the agent's
[configuration reference](../../admin-guide/providers/site-agent/docs/configuration.md).

## Run the agent with the configuration from Waldur

### Write the bootstrap file

The quickest way is to [generate the file](#generate-the-agent-configuration-file) with
**Read from Waldur** and fill in its secrets. To write it by hand, set
`configuration_source: waldur` on the offering in the agent's file. The offering may then
hold only these keys:

- `waldur_api_url` and `waldur_offering_uuid`;
- `waldur_api_token`, or `oidc_token_url`, `oidc_client_id` and `oidc_client_secret`;
- `verify_ssl`;
- `configuration_source`;
- `name`, optionally. Waldur's offering name is used otherwise;
- `backend_settings` with the secrets only, at the paths Waldur lists for the offering.

```yaml
timezone: "UTC"
log_level: "INFO"

offerings:
  - name: "HPC cluster"
    configuration_source: waldur
    waldur_api_url: "https://waldur.example.com/api/"
    waldur_api_token: "<agent token>"
    waldur_offering_uuid: "<offering UUID>"
    verify_ssl: true
    backend_settings:
      ldap:
        bind_password: "<LDAP bind password>"
```

Any other key fails the load with an error that names it. A setting that looks configured in the
file but would be replaced by Waldur's is never accepted silently.

To see which secrets an offering needs, open the
[What the agent loads](#check-what-the-agent-loads) tab, or read
`GET /api/marketplace-provider-offerings/<offering UUID>/site_agent_config/`. Its `secrets` list
gives the path of each secret, the backend that reads it and whether it is required. A secret
marked `required_with_parent` is needed only when its block, such as `ldap`, is configured.

The offering UUID and the Waldur API URL are shown on the offering's **Edit** tab under
**Integration → Credentials**.

### Choose a token for the agent { data-mentions="setting:PAT_ENABLED" }

Use a personal access token made from the `site_agent` template. It carries
`OFFERING.MANAGE_AGENT` and the other scopes the agent needs, and is bound to the one offering. It
can load the agent configuration, but it cannot change it.

To create one:

1. Open the offering's **Edit** tab, then **Integration → Credentials**.
2. Click **Actions → Create agent token**. The token wizard opens with the `site_agent` template
   and this offering already selected.

    ![Create agent token in the Credentials actions](../img/site-agent-create-agent-token-menu.png)

3. Choose the optional features the agent needs, such as **Sync offering components**.
4. Finish the wizard and copy the token into the agent's file as `waldur_api_token`. The secret
   dialog also shows the connection part of the agent's configuration, ready to download.

#### A dedicated agent user (staff)

Staff have no role on most offerings, so their own token would need the global **Staff access**
permission and would reach everything. The wizard therefore offers staff **A new dedicated agent
user (recommended)** instead: Waldur creates a user that only manages the offering, has no
password and acts only through its tokens, and the token belongs to that user. Leave the username
empty to use the one suggested.

To let one agent serve several offerings with one token, pick them under **Also serve these
offerings**. The new user becomes the manager of each, and the token works for all of them.
Optional features must be available on every offering you pick.

![A dedicated agent user serving two offerings](../img/site-agent-token-dedicated-user.png)

The next step says whose token it is, and the review lists every offering:

![The token belongs to the new user](../img/site-agent-token-limits.png)

![Review of a token for two offerings](../img/site-agent-token-review.png)

The agent's configuration in the secret dialog then has one entry under `offerings:` for each
offering, all with the same token:

![The configuration lists both offerings](../img/site-agent-token-secret.png)

Creating a token asks you to confirm it is you. Staff who sign in only through an identity
provider and have no password or passkey in Waldur can create a dedicated agent user without that
step; Waldur records it in the audit log.

The item is shown to the offering's managers and to the owners of its organization, when that
organization is a service provider. Waldur offers no agent token for an offering whose organization
is not a service provider, so the item does not appear there.

Through the API, the template's endpoints are `GET /api/personal-access-tokens/templates/` and
`GET /api/personal-access-tokens/template_targets/?template=site_agent`. See
[Personal access tokens](../../developer-guide/personal-access-tokens.md) for how to create the
token there, and for the dedicated agent user that staff can create for an offering.

### Manage agent tokens { data-mentions="setting:PAT_ENABLED" }

A dedicated agent user's token belongs to that user, not to the staff member who created it, so
it is not listed under the staff member's own personal access tokens. Staff find it under
**Agent tokens**, below **Credentials** on the offering's **Integration** tab, which lists every
agent token that serves the offering:

![Agent tokens of an offering](../img/site-agent-tokens-card.png)

The row actions are:

- **Rotate** — revoke the token and issue a new one for the same user, with the same offerings,
  permissions and expiration date. The new secret is shown once, with the agent configuration for
  every offering the token serves. Replace `waldur_api_token` on the agent host and restart the
  agent: the old token stops working at once.
- **Add to another offering** — the user becomes the manager of one more offering, and the same
  token works there too. The secret does not change.
- **Remove from this offering** — the token stops working for this offering, and its user stops
  being the offering's manager, unless another of its tokens still serves the offering. The role
  is removed even if it was also granted by hand. The token's last offering cannot be removed:
  revoke the token instead.
- **Revoke** — the token stops working. Its user and roles remain.

![Agent token row actions](../img/site-agent-token-row-actions.png)

**Add to another offering** asks for the offering, then shows the entry to add under
`offerings:` in the agent's existing configuration. Use the token the agent already has: the
secret is not shown again.

![Adding an offering to an agent token](../img/site-agent-token-add-offering.png)

![The entry to add to the agent's configuration](../img/site-agent-token-add-offering-entry.png)

Staff see every agent token under **Administration → System management → Site agents → Agent
tokens**, with **Rotate**, **Add to another offering** and **Revoke**. **Remove from this
offering** is only on an offering's page.

![All agent tokens in Administration](../img/site-agent-tokens-admin.png)

Rotating a token and adding an offering ask the staff member to confirm it is them, like creating
one. Staff who sign in only through an identity provider and have no password or passkey in Waldur
are not asked. Every change is recorded in the audit log of the agent user and of the staff member.

!!! warning
    For staff who sign in only through an identity provider, whoever holds their session can
    create an agent user, add offerings to an agent token or rotate one and take its secret, with
    no further check. The token holds the offering manager's rights on each offering it serves
    until it expires. Where that matters, require passkeys for staff
    (`PASSKEY_ENFORCED_FOR_STAFF`): these actions then need a session confirmed with a passkey.

### Use another credential

Other credentials work too. To load the configuration, the token's user must be allowed to update
the offering's integration or to run its agent. To run the agent as well, the user needs a role
such as offering manager. An offering manager's own API token works, but it also allows changing
the agent configuration. Whoever holds the agent's token can do what the token allows, so prefer
the template token.

### What happens when the agent starts

For each offering with `configuration_source: waldur`, the agent:

1. calls `GET /api/marketplace-provider-offerings/<offering UUID>/site_agent_config/` with the
   offering's credentials;
2. adds the secrets from its local file to `backend_settings`;
3. checks that every required secret is set and not empty;
4. validates the result like a local configuration;
5. logs the offering, the configuration `version` Waldur reports, and the source.

Waldur's answer never changes how the agent reaches Waldur. The API URL, the offering UUID, the
credentials, `verify_ssl` and `configuration_source` always come from the local file.

The `version` is a hash of the whole offering configuration that Waldur serves. It changes when,
and only when, that configuration changes. Compare the version in the agent's log with the one
Waldur returns now to see whether the agent runs the latest configuration.

### Apply a change to the configuration

The agent reads its configuration once, when the process starts. A change takes effect only
after you restart the agent's services. That applies to every part Waldur serves, not only the
agent configuration:

- a change to the agent configuration;
- a change to the offering's name or its **Accounting** components;
- a change to the offering's SLURM periodic usage policy;
- a Waldur upgrade that brings new plugin defaults.

The agent's services run one per mode, and each serves every offering in the agent's file. To
restart all of them on the host:

```bash
systemctl restart 'waldur-agent-*'
```

#### See whether the agent needs a restart

Each of the agent's services reports the configuration version it loaded to Waldur: at start,
then every 10 minutes (`WALDUR_SITE_AGENT_CONFIGURATION_CHECK_PERIOD_MINUTES`, `0` turns it off).
When Waldur serves another version, the agent logs a warning that names what changed, never a
value:

```text
Offering HPC monthly (<offering UUID>): restart needed - the agent runs configuration version
<loaded> but Waldur serves <current>; changed: backend setting allocation_prefix; component node
(unit_factor)
```

Waldur keeps the version each service loaded. Read it, with what changed since, at
`GET /api/marketplace-site-agent-identities/<identity UUID>/configuration_status/`; find the
offering's agent identity with
`GET /api/marketplace-site-agent-identities/?offering_uuid=<offering UUID>`. It lists one
row per service of the agent (`agent_mode`), with `loaded_version`, `current_version`,
`reported_at` and `restart_needed`, and the changes by section and key: a role, a backend
setting, a component field or the periodic usage policy.

In HomePort, the offering's **Agent configuration** card has a button in its header once an
agent service has reported: **Restart needed** when a service runs an older version than Waldur
serves, **Agent runs the current configuration** otherwise. It opens the same list: each
service, the version it loaded, when it last reported and what changed since. Staff see it too
under **Administration → Site agents**, in an agent's expanded row.

The report needs a site agent release after 1.0.8. An older agent reports nothing, and the
version in its log is the only way to tell.

### Fix an agent that stops at startup

The agent does not start with a configuration it could not load. It exits with status 1 and one
error line that names the offering and the cause, when:

- Waldur cannot be reached;
- Waldur answers with an error, such as 401 for invalid credentials, 403 for a token without
  permission, 404 for an unknown offering, or 400 for an offering that is not a site agent
  offering;
- the file holds a key that is not allowed;
- a required secret is missing;
- the file sets a secret for a block that Waldur does not configure, such as
  `ldap.bind_password` when the configuration in Waldur has no `ldap` block;
- the configuration Waldur serves fails the agent's own validation.

There is no cached copy to fall back on. An agent that cannot reach Waldur could not process
orders or report usage either. The agent's systemd units restart it after 30 seconds, so it
starts once the cause is fixed. See the agent's
[deployment guide](../../admin-guide/providers/site-agent/docs/deployment.md) for its logs.

### Check a locally configured agent for drift

An offering that the agent still configures from its local file is compared with what Waldur
would serve for it, each time the agent starts. Each difference is logged as a warning that names
the offering and what differs:

- per component: `accounting_type`, `unit_factor`, `unit_factor_reporting`, `limit`, and a
  component Waldur does not have;
- per role: the backend, with both values;
- per backend setting: the key only. The value is never logged, as it may be a credential.

The check never stops the agent. If Waldur is unreachable or the token may not read the
configuration, the agent only logs a debug message.

### Move an agent to the configuration from Waldur

1. Set the agent configuration in Waldur to match the agent's current file.
2. Restart the agent and read its drift warnings. Fix the configuration in Waldur until there
   are none.
3. Replace the offering in the file with the bootstrap keys and `configuration_source: waldur`,
   keeping the secrets. Generating the file with **Read from Waldur** gives you these keys.
4. Restart the agent and check that it logs the configuration version.

### Stop using `waldur_site_load_components`

`waldur_site_load_components` is deprecated. It created the offering's components in Waldur from
the agent's `backend_components`. Configure the components in the offering's **Accounting**
instead, and use `configuration_source: waldur`. The command skips offerings whose
configuration comes from Waldur.

## Who can change the agent configuration

Two permissions guard the agent configuration. Reading it on the offering, and changing it,
needs `OFFERING.UPDATE_INTEGRATION`. A change to the parts that decide where the agent connects,
what it runs and what access it grants needs `OFFERING.UPDATE_AGENT_CONFIGURATION` as well. The
agent itself can also load the configuration with `OFFERING.MANAGE_AGENT`, which is what the
`site_agent` token template carries.

By default, the roles hold these permissions:

| Permission | Organization owner | Service provider manager | Offering manager |
|------------|:------------------:|:------------------------:|:----------------:|
| `OFFERING.UPDATE_INTEGRATION`: read and change the agent configuration | Yes | Yes | Yes |
| `OFFERING.UPDATE_AGENT_CONFIGURATION`: change its trust-sensitive parts | Yes | Yes | Yes |
| `SERVICE_PROVIDER.GET_API_SECRET_CODE` on the organization: generate the YAML file | Yes | No | No |
| `OFFERING.MANAGE_AGENT`: run the agent and load its configuration | Yes | No | Yes |

### Which changes need `OFFERING.UPDATE_AGENT_CONFIGURATION`

A change to any of these needs the permission. Adding, removing or emptying a value counts as a
change.

- any role backend and `custom_backends`;
- any key of `event_settings`;
- `resource_import_enabled`, `username_reconciliation_enabled` and
  `preserve_unmanaged_backend_users` in `agent_settings`. `omit_anomalous_usage_components` does
  not need it;
- a backend setting that the plugin catalogue marks as sensitive, such as SLURM's `ldap.uri`,
  `rest_api.url` and `rest_api.token_file`, or the Waldur plugin's `target_api_url`;
- a backend setting that none of the backends in use declares. With a custom backend this can be
  every setting.

Any other change, such as a SLURM account prefix, needs only `OFFERING.UPDATE_INTEGRATION`.
Without the permission, Waldur refuses the save with 403 and lists the settings you may not
change. When an offering is created with a configuration, the permission is checked on its
organization.

### Why the permission controls the agent host

!!! warning
    With `configuration_source: waldur`, whoever may change the agent configuration decides, at
    the agent's next restart, where the agent connects, what it runs and what access it grants.
    That includes where the secrets in the agent's local file are sent. For example:

    - an LDAP `uri` changed in Waldur receives the local LDAP `bind_password`;
    - a token file path, such as SLURM's `rest_api.token_file`, makes the agent read that file on
      its host and send its content to the configured endpoint;
    - a STOMP host with `websocket_use_tls: false` receives the agent's API token in plain text.

    With a local file, the person who copies a generated file onto the host sees such a change
    before the agent acts on it. Here nobody does.

Treat `OFFERING.UPDATE_AGENT_CONFIGURATION` as control over the agent host. Grant the roles that
hold it, and any token that carries it, only to people you would let edit the agent's
configuration file.

If that is too broad for your site, either:

- keep the offering on `configuration_source: local`; or
- ask your Waldur administrator to remove the permission from the roles that should not have it,
  for example with
  [`waldur override_roles`](../../admin-guide/mastermind-configuration/cli-guide.md#override_roles).
