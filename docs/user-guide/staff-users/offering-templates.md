# Offering templates

An offering template describes a site agent offering: its components, plans and prices, its
site agent configuration and its SLURM periodic usage policy, with parameters that a service
provider fills in. Service
providers [create offerings from the published templates](../service-provider-organization/adding-an-offering.md#create-a-site-agent-offering-from-a-template),
so a new cluster gets a configuration that is known to work instead of one typed in by hand.

Secrets, files, screenshots, organizations and resources are never part of a template.

For a cluster sold as several offerings and served by one agent, see
[One site agent for a cluster sold as several offerings](../service-provider-organization/site-agent-for-several-offerings.md).

Only staff can create, edit, publish or delete templates. Service providers see only the
published ones, when they create an offering.

## Find the templates

Open **Administration**, select **Offerings** in its marketplace menu, then the
**Offering templates** tab. Each template is listed with its offering type, its current version,
whether it is published, and when it was last modified. Expand a row to see the template's
description, components, plans and parameters, with the setting each parameter fills in.

![The offering templates of a portal](../img/offering-templates-list.png)

## Add a template

There are three ways to add one:

- **From an offering.** In a site agent offering's actions, click **Save as template**, then give the
  template a name and, optionally, a description. The offering, its components, plans, agent
  configuration and periodic usage policy are saved as a template. The new template is not published.
- **From a preset.** Click **Load preset** and select the presets this portal ships. Each preset
  loaded becomes a template of its own, which keeps no link to the preset. Tick
  **Publish after loading** to offer the templates right away.
- **By hand.** Click **Add**, then enter the name, the description shown to service providers,
  the offering type, and the template's document.

## Write a template

A template's document has the sections of an offering export, each optional:

| Section | What it holds |
|---------|---------------|
| `schema_version` | `1` |
| `offering` | The offering's fields, such as `description`, `shared` and `billable`. The name, type and category are given when an offering is created |
| `plugin_options`, `resource_options` | The offering's options, such as `supports_pausing` or `username_generation_policy` |
| `agent_configuration` | The site agent configuration: the plugin for each role, `backend_settings`, `event_settings`, `agent_settings` |
| `components`, `plans` | The components and their billing, the plans and their prices |
| `endpoints`, `terms_of_service` | The access endpoints and terms of service |
| `slurm_periodic_usage_policy` | The SLURM periodic usage policy, see [below](#the-periodic-usage-policy) |
| `parameters` | What the service provider fills in, see [below](#parameters) |

Secrets are refused anywhere in the document: they stay in the agent's file on its host.
Organization groups, screenshots, files, resources and people are refused as well.

### Parameters

A parameter is a value the service provider fills in when creating an offering. Each one has:

- `key`: lowercase letters, digits and underscores, such as `cluster_name`;
- `label` and `description`, shown in the **Parameters** step;
- `type`: `string`, `integer`, `number` or `boolean`;
- `required` and `default`;
- optionally `choices`, a list of allowed values, or `pattern`, a regular expression a string
  must match;
- `paths`: where the value goes in the document, such as
  `agent_configuration.backend_settings.cluster_name`. One value may fill several paths: the
  cluster name is usually both `offering.backend_id` and SLURM's `cluster_name`. A list item is
  named by its index, such as `components.0.limit_amount`.

Expand a template's row in the list to see its parameters, the paths each one fills, and the
periodic usage policy, when the template has one:

![The parameters and the periodic usage policy of a SLURM template](../img/offering-template-parameters.png)

A parameter fills the sections `offering`, `plugin_options`, `resource_options`,
`agent_configuration`, `components`, `plans` and `endpoints`. Its paths must lead into the
document, and must hold no value there: the parameter supplies it. To fill a setting inside a
block, keep the block in the document without that setting. For a SLURM cluster reached over
slurmrestd, for example, the template holds the block with what is the same on every cluster:

```json
"rest_api": {"api_version": "v0.0.44", "token_env": "SLURM_JWT"}
```

and a parameter with the path `agent_configuration.backend_settings.rest_api.url` asks for the
address of the cluster's slurmrestd. A setting the agent cannot run without, such as that one,
needs a required parameter or one with a default.

**Save as template** turns the values that tie an offering to one cluster into parameters: the
cluster name, the host name, the account prefixes, the username policy and the like. The
account prefixes keep the offering's values as defaults.

### The periodic usage policy

`slurm_periodic_usage_policy` holds the offering's SLURM periodic usage policy, in the field names
of the policy itself:

```json
"slurm_periodic_usage_policy": {
  "apply_to_all": true,
  "actions": "notify_organization_owners,request_slurm_resource_downscaling,request_slurm_resource_pausing",
  "limit_type": "GrpTRESMins",
  "grace_ratio": 0.2,
  "carryover_enabled": true
}
```

- `apply_to_all` must be given. `false` makes a policy that applies to no organization until
  organization groups are added to it.
- `period` follows the limit period of the template's limit-based components, and may be left out.
- `component_limits_set` names components by their type, which must be a component of the
  template.
- The `notify_external_user` action is refused: a template carries no people.

Fields left out take the policy's defaults. An offering created from the template gets the
policy in the same step. **Save as template** takes the offering's policy, without its
organization groups and without `notify_external_user`.

## Publish a template

A template is offered to service providers only while it is published. Toggle **Published** in
the list, or in the template's **Edit** dialog. An unpublished template stays in the list for
staff, and offerings already created from it are not affected.

## Change a template

Click **Edit** in the template's actions. Each change to the template's document is kept as a
version: **Version history** lists them, and shows the document of each.

Offerings created from the template keep the version they were created from and are not
changed. Their **Template differences** show where they differ from that version and from the
latest one, see
[Compare with the offering template](../service-provider-organization/site-agent-configuration.md#compare-with-the-offering-template).

Deleting a template does not affect the offerings created from it, but they can no longer be
compared with it.

## Through the API

Templates are at `/api/marketplace-offering-templates/`. Staff create, update and delete them
there, and list their versions at `/api/marketplace-offering-templates/<template UUID>/versions/`.
`GET /api/marketplace-offering-templates/presets/` lists the presets, and
`POST /api/marketplace-offering-templates/load_preset/` loads them.
`POST /api/marketplace-provider-offerings/<offering UUID>/save_as_template/` saves an offering as
a template.
