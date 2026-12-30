# OpenStack

Waldur integrates with OpenStack-based clouds through a single OpenStack plugin. It
provisions and manages OpenStack projects (tenants) together with the compute, network and
storage resources inside them, and exposes them for self-service ordering through the Waldur
marketplace.

## Requirements

OpenStack releases known to work:

- Queens
- Rocky
- Stein
- Train
- Ussuri
- Victoria
- Wallaby
- Xena
- Yoga
- Zed
- Antelope

Newer releases are generally compatible, as Waldur talks to OpenStack through the standard
service clients (Keystone v3, Nova, Cinder, Neutron and Glance).

To integrate an OpenStack-based cloud as a shared provider, the following data is required:

- URL of Keystone's public endpoint (v3).
- Network access from the Waldur server to the public interfaces of Keystone, Nova, Cinder,
  Neutron and Glance.
- Admin credentials (username/password) and the domain name (if a non-default domain is used).
- External network UUID — the network connected by default to the OpenStack projects (tenants)
  that Waldur creates.

!!! tip "Check a cloud before onboarding it"
    The [OpenStack compatibility check](openstack-compatibility/index.md) runs every OpenStack
    operation Waldur performs against your cloud through your Waldur deployment, and reports
    which ones work. Run it before you onboard a new cloud or after you upgrade one.

## Marketplace offerings

OpenStack is exposed to end users through three marketplace offering types:

- **OpenStack.Tenant** — provisions an OpenStack project (tenant) with quotas for cores, RAM and
  storage, an internal network, a subnet and a router, and connects it to the external network.
- **OpenStack.Instance** — provisions a virtual machine inside a tenant.
- **OpenStack.Volume** — provisions a block-storage volume inside a tenant.

### Tenant provisioning options

When ordering a tenant, the following options are available:

- `subnet_cidr` — CIDR of the default private subnet.
- `availability_zone` — default availability zone for the tenant.
- `security_groups` — security groups to create in the tenant.
- `skip_connection_extnet` — do not connect the tenant to the external network.
- `skip_creation_of_default_router` — do not create the default router.
- `skip_creation_of_default_subnet` — do not create the default subnet.

### Offering options

Per-offering settings control how tenants behave:

- `storage_mode` — `fixed` for a single storage quota, or `dynamic` for per-volume-type quotas.
- `max_instances`, `max_volumes`, `max_security_groups` — upper bounds enforced within a tenant.
- `default_internal_network_mtu` — MTU applied to networks created in the tenant (68–9000).
- `usage_poll_interval_minutes`, `billing_source`, `bill_inactive_instances` — how usage-based
  plans are polled and what they bill; see [Usage-based billing](#usage-based-billing).
- `bill_flavor_gpus` — bill the GPUs of servers by the hour; see [GPU billing](#gpu-billing).

### Default marketplace categories

Two of the three OpenStack offering types have a **default category** flag on a marketplace
category, used when Waldur auto-creates offerings during an OpenStack import:

| Flag | Used for |
|---|---|
| `default_vm_category` | the category new **instance** offerings are placed in |
| `default_volume_category` | the category new **volume** offerings are placed in |

At most one category may carry each flag; Waldur rejects an attempt to set a flag that another
category already holds. Both categories are created automatically, with their flags set, the first
time an OpenStack environment is imported — so under normal operation there is nothing to configure.

To set one by hand, go to **Administration → Marketplace → Categories** in Homeport, open the row's
actions menu and choose **Edit**. The flags are at the bottom of the dialog:

![Default category flags in the category edit dialog](img/openstack-default-category-flags.png)

They are also settable through the API as a staff user, and on the category in the Django admin site:

```bash
curl -X PATCH \
  -H "Authorization: Token $WALDUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"default_vm_category": true}' \
  https://waldur.example.com/api/marketplace-categories/<category-uuid>/
```

!!! note "`TENANT_CATEGORY_UUID` and friends are not something you need to set"
    Older releases published `INSTANCE_CATEGORY_UUID`, `VOLUME_CATEGORY_UUID` and
    `TENANT_CATEGORY_UUID` under `WALDUR_MARKETPLACE_OPENSTACK` in the `/api/configuration/`
    response. Nothing has consumed them since 2023, and they are no longer published.

    If you are on a release that still shows them, seeing `null` is harmless — no behaviour depends
    on the value. In particular there is **no** `default_tenant_category` equivalent to the two
    flags above: nothing in Waldur reads that flag, so a null `TENANT_CATEGORY_UUID` is expected
    rather than a misconfiguration to fix.

## Supported resources

The plugin discovers and manages the full set of OpenStack resources:

- **Compute** — instances, flavors and server groups (affinity / anti-affinity, including soft
  variants). Instances support cloud-init user data, config drive, SSH key injection, multiple
  network ports and boot-from-volume.
- **Networking** — networks, subnets, ports, routers, floating IPs and security groups (ingress
  and egress rules, TCP/UDP/ICMP, IPv4 and IPv6). Cross-tenant network sharing is supported via
  RBAC policies (`access_as_shared` and `access_as_external`).
- **Storage** — volumes and volume types, with resize, retype and boot-from-image. Snapshots
  and full instance backups are supported, each with a retention period after which they are
  cleaned up automatically.
- **Images and availability zones** — images and per-resource availability zones for instances
  and volumes.

Quotas are enforced and kept in sync at the service, tenant and project levels, and resource
state is reconciled with the backend on a periodic schedule.

## Billing

Tenant offerings are billed on quota limits using monthly components:

- **Cores** — vCPU limit.
- **RAM** — memory limit, in GB.
- **Storage** — total storage limit, in GB.

In `dynamic` storage mode, a separate storage component is created for each OpenStack volume
type (for example `storage_ssd`), so that each volume type can be billed independently.

### Usage-based billing

Under a usage-based plan, Waldur polls each tenant's usage every `usage_poll_interval_minutes`
(15–1440, default 60) and bills each component as its current value multiplied by the time since
the previous poll. `billing_source` decides where cores and RAM come from: `quota` (default)
reads Nova's quota usage, and `placement` reads Placement allocations, which also bills vGPU,
PCI and custom resource classes. Storage always comes from Cinder.

Both sources count stopped and suspended servers as if they were running (only shelved-offloaded
servers can drop out, depending on how Nova counts usage). To bill compute for running
servers only, turn off `bill_inactive_instances` (**Bill stopped instances** on the offering's
Billing tab; on by default). With it off, the cores, RAM and other compute of a server are left
out of a poll interval when the server was `SHUTOFF`, `SUSPENDED`, `SHELVED` or
`SHELVED_OFFLOADED` for the whole of it:

- At every poll Waldur reads each server's status and the time Nova last changed it, and keeps
  that time for the next poll. A server is left out only if it is stopped now and its last-change
  time is exactly what the previous poll read. Every start, stop, suspend or resume moves that
  time, and tenants cannot set it. Only Nova's own values are compared, so a Nova clock that runs
  behind or ahead of Waldur's does not matter.
- The first poll after the option is turned off has nothing to compare with, so it bills every
  server.
- So the interval in which a server stops is still billed, and it is billed from the next one
  on only if it runs again. Stopping servers just before a poll, or pulling quotas by hand, does
  not take running time off the bill.
- `PAUSED` servers keep their memory on the host, and `ERROR` or a transitional status says
  nothing about whether a server runs, so those are billed.
- Storage is billed either way: a stopped server's volumes still exist.
- When the server list cannot be read from Nova, that poll bills every server, as if the
  option were on, and logs a warning.

Say in the plan description whether stopped servers are billed, so that customers know before
they order.

### GPU billing

Turn on `bill_flavor_gpus` (**Bill GPUs by flavor** on the offering's Billing tab; off by default)
to bill passthrough GPUs by the hour. It works under limit-based and usage-based plans alike.

At every poll Waldur reads the `pci_passthrough:alias` extra spec of each server's flavor, adds up
the GPUs of each model in the tenant, and bills that number multiplied by the hours since the
previous poll. A flavor with `B200_180G:2` counts as two GPUs of the model `B200_180G`:

```bash
openstack flavor set gpu.b200.2 --property "pci_passthrough:alias"="B200_180G:2"
```

Each model needs a usage-based component on the offering whose **Internal name** is exactly the
alias name, including case. A model without a component is not billed: Waldur logs a warning, and the
offering page tells the provider. The same models are listed at
`/api/marketplace-openstack-offering-pci-aliases/<offering UUID>/`.

The virtual machine form lists the same aliases in a **GPU** column, whether or not
`bill_flavor_gpus` is on. The column appears when at least one flavor of the VPC has an alias, after
Waldur has next synchronized the flavors. An alias for another kind of PCI device, such as a network
card, is listed there too. GPUs offered in another way, such as vGPUs, are not.

GPUs are billed for as long as Nova keeps them assigned to a server:

| Server | GPUs billed |
|---|---|
| Running, paused, stopped, suspended, or shelved but not yet offloaded | Yes |
| Shelved and offloaded | No, from the first full poll interval after offloading |
| Never started because no host had a free GPU | No |
| Deleted | No |

`bill_inactive_instances` does not change this: a stopped server still holds its GPUs, and nobody
else can use them.

Each poll also records how the GPU hours it added divide between the servers. Customers see this on
the invoice, and the API lists it at `/api/marketplace-openstack-server-usages/`.

For the steps, and for what happens to tenants that exist already, see
[Billing GPUs by the hour](../../user-guide/service-provider-organization/adding-an-offering.md#billing-gpus-by-the-hour).

## Organization-specific external networks

A specific external network can be assigned to all OpenStack tenants created by a given
organization on a given provider. When a tenant is created, Waldur resolves the external
network to connect to in the following order:

1. The external network set on the tenant itself.
2. The external network configured for the organization on that provider.
3. The provider's default external network.

The tenant's default router is then connected to the resolved external network, and the
tenant's external network reference is recorded for floating IP allocation.

A VM's floating IP does not always come from that network. Waldur takes the uplink of a
router connected to the VM's subnet — the router on the subnet's gateway IP when there are
several — as long as the network is designated for the tenant: the tenant's own network, the organization's
external network on the provider (which replaces the provider's default for that
organization), the provider's default, a network marked shared in Neutron, or one shared to
the tenant as external. External networks are usually `router:external` without Neutron's
`shared` flag, so the defaults above are what make a router's uplink usable. A router whose
gateway points at any other non-shared network is skipped; another designated router of the
subnet is used if there is one, and the tenant's network otherwise.
See [Router external gateway management](../../user-guide/customer-organization/router-external-gateway.md).

A routine tenant pull keeps the stored external network while one of the tenant's routers
still uses it. The admin action **Attempt to lookup and set external network id of the
connected router** replaces it with the uplink of the router on a subnet's gateway IP.

## Networks shared by projects Waldur does not manage

Providers often keep shared networks — a provider LAN, a storage network — in the cloud's
`admin` project or a service project, and hand them to customer tenants with a Neutron RBAC
policy:

```bash
openstack network rbac create --type network --action access_as_shared \
  --target-project <tenant project id> <network>
```

Waldur picks such a share up on the tenant's next pull, even though the owning project is not
a Waldur tenant. The share is discovered from the RBAC policy itself — Neutron does not return
networks shared with a project when an admin lists that project's networks.

A network shared with every project at once reaches every Waldur tenant of the provider the
same way, with no policy per project. That is a policy with `--target-project '*'`, which is
also what `openstack network create --share` and `openstack network set --share` create:

```bash
openstack network rbac create --type network --action access_as_shared \
  --target-project '*' <network>
```

A tenant ordered through Waldur pulls its shares while it is being created, so such a network
can be used for the tenant's first VM. Each tenant has its own record of the share, and a policy
naming a tenant takes the place of the wildcard for that tenant.

!!! tip "Public IPv6 on a provider network"
    When the shared network carries a public IPv6 subnet, a VM gets a public address by having a
    port on that subnet. Order the tenant's own subnet first and the provider's IPv6 subnet
    second: the first port is the VM's first interface, the one it reaches DHCP and the metadata
    service on (and so receives its SSH key). If the network is also the external network, its
    IPv4 floating-IP subnet is listed as well; VMs belong on the IPv6 subnet.

**How it appears.** Waldur records the owning project as an *unmanaged* tenant
(`is_managed: false`) in a project named `<provider> provider networks`, under the provider's
organization. Waldur only reads it: it holds no credentials for it, never provisions, bills,
pulls with tenant credentials or deletes it, and refuses every change to it, its networks and
their subnets through the API. Only the networks it shares with Waldur tenants are imported,
together with their subnets.

Each of those subnets carries a `tenant_is_managed` field saying which kind of owner it has.
It is `false` for a subnet of a network shared into a tenant from a project Waldur does not
manage, and `true` otherwise, so an API client can tell a subnet the tenant owns from one it
merely reaches through a share.

**What the tenant can do.** The shared network and its subnets are listed in the tenant's
Networks and Subnets tabs and can be used like the tenant's own:

- VMs can be ordered on the shared subnet, and ports created on the shared network; both belong
  to the tenant.
- The shared subnet can be attached to the tenant's router, which also lets a VM on it get a
  floating IP through that router.
- Security groups can be set on the tenant's ports on the network.

Two things stay with the network's owner:

- **Sharing.** The share can be created, changed or revoked only in OpenStack, not from Waldur.
- **Allowed address pairs.** Neutron's default policy lets only the network's owner or an
  administrator set allowed address pairs on a network, so a tenant's request for a port on a
  shared network is refused, and Waldur reports that refusal.

**When the share ends.** Revoking the policy (Neutron refuses while the tenant still has ports on
the network) removes the network from Waldur on the tenant's next pull; deleting the tenant does
the same at once. Revoking a wildcard share does the same for each tenant on its next pull. Once
a project shares nothing with any Waldur tenant, its unmanaged tenant is removed as well. Only
Waldur's records are removed — the network stays in the cloud.

!!! note
    `access_as_external` policies, wildcard or targeted at single projects, are not imported this
    way. External networks are configured on the offering instead (see above).

## Project members' own access to tenants

When Waldur and OpenStack sign users in through the same identity provider, for example
Keycloak, Waldur can give the members of a project their own access to the project's tenants.
They then use the tenants with their own identity in Horizon or the OpenStack CLI, and nobody
has to share the tenant's credentials. Waldur keeps their Keystone roles in step with their
project roles, but it never creates Keystone users: Keystone has to know the users already.

### What members get

| Waldur project role | Keystone roles on the tenant |
|---------------------|------------------------------|
| Member | the member role (`member` by default) |
| Administrator, manager | the member role and the admin role (`manager` by default) |

Custom project roles cloned from one of these roles get the same access; other custom roles
get none. Customer roles grant nothing. Removing a user from the project, or deactivating
them in Waldur, revokes the roles.

The admin role is granted in addition to the member role because Nova, Neutron, Cinder and
Octavia check `role:member` itself, and `manager` implies `member` only on clouds bootstrapped
with OpenStack 2023.2 or later. A role that does not exist in Keystone, such as `manager` on an
older cloud, is skipped with a warning. Do not use `admin` as the admin role: most OpenStack
services treat it as administration of the whole cloud.

### Prepare Keystone

Keystone has to hold the identity provider's users in one domain. Pick how Waldur finds them
there:

- **Keystone user ID**: a domain-specific identity driver that uses the identity provider's
  subject, without dashes, as the Keystone user ID, such as the third-party
  [keystone-keycloak-backend](https://github.com/vexxhost/keystone-keycloak-backend). Use it
  with the default **Username** field, which holds the subject for users who signed up through
  the identity provider.
- **Keystone user name**: a domain-specific driver that names users by their username or email.
  Choose the Waldur user field that holds the same value, such as **Email** or **Preferred
  username**. A value that matches no user in the domain, or more than one, is skipped.
- **Keystone federation**: standard Keystone federation (`OS-FEDERATION`, for example OpenID
  Connect through the `mapped` plugin and Horizon single sign-on). Keystone creates a user the
  first time someone signs in to OpenStack, and Waldur finds that user by identity provider,
  protocol and the user's federated identity. The mapping has to:
    - set the user's `id` (or, if it sets none, `name`) to the same value as the Waldur user
      field you choose: the subject (`sub`) for **Username**, the email claim for **Email**;
    - put the users in the domain you configure as the federated user domain, either through
      the mapping's `domain` or as the identity provider's domain.

Waldur's service account needs to list the users of that domain and to grant and revoke roles
on the tenants. The admin credentials of the offering already allow it.

### Configure the offering

Open the OpenStack offering's **Integration** tab, go to **Provisioning configuration** and
open the **Federated access** tab:

| Field | Default | Set it to |
|-------|---------|-----------|
| Federated user domain | empty: disabled | the name of the Keystone domain that holds the identity provider's users |
| Federated member role | `member` | the Keystone role for every project member |
| Federated admin role | `manager` | the Keystone role for administrators and managers; `member` gives them no more than members |
| Federated user field | Username | the Waldur user field that identifies the user: Username, Email, Civil number or Preferred username |
| Federated user match | Keystone user ID | how Keystone holds the users, see [Prepare Keystone](#prepare-keystone) |
| Federated registration method | empty: every member | the identity provider's name, for example `keycloak`, so local accounts are not looked up in Keystone |
| Federated identity provider ID | empty | the Keystone identity provider ID; required for Keystone federation |
| Federated protocol ID | `openid` | the Keystone federation protocol of that identity provider |

**Preferred username** is a claim of the identity provider, not a Waldur field. Add it to the
identity provider's extra fields in Waldur, so it is saved when the user signs in.

Saving the fields grants the roles on every tenant of the offering straight away. Clearing the
federated user domain switches the feature off and revokes the two roles from every user of that
domain on the offering's tenants, including assignments made outside Waldur. Changing the domain
does the same for the old domain, and renaming a role revokes the old role.

### When roles change

Waldur updates a user's roles when their project role is granted, changed or revoked, when they
are deactivated or reactivated, and when they sign in through the identity provider (except
with the Username field, which does not change). A new tenant gets its members' roles once it
has been created, and a tenant moved to another project gets the new project's members. An hourly job reconciles every tenant, and revokes roles left
behind, for example by a user deleted at the identity provider.

Every role granted or revoked is recorded as an event on the tenant, its project and its
organization (`openstack_tenant_federated_role_granted` and
`openstack_tenant_federated_role_revoked`).

### Limitations

- **First sign-in with Keystone federation.** Keystone only knows a federated user after their
  first OpenStack sign-in, so a new member sees no projects in Horizon the first time. Waldur
  grants the roles at the next hourly run, and the projects show when the user signs in again.
  With a Keystone user ID driver, a user Keystone has not listed or looked up yet is skipped
  the same way.
- **Waldur owns the two configured roles for the domain's users.** On the tenants it syncs,
  Waldur revokes the member and admin roles from any user of the federated user domain who is
  not entitled to them in Waldur, including roles granted by hand in Horizon or the CLI. Give
  such a user access by adding them to the Waldur project instead. Other roles, users of other
  domains, the tenant's own user and Waldur's service user are left alone.
- **Federation mappings that assign projects.** With mapping schema 3.0 (Keystone 2026.1), a
  mapping that assigns projects removes, at every sign-in, the direct project roles it does not
  list, including those Waldur grants. Do not let such a mapping assign projects to the same
  users.
- **Group access.** Access through Keystone groups, for example groups assigned by a mapping, is
  not visible to Waldur, and removing the user from the Waldur project does not take it away.

For the full behaviour, see the
[OpenStack plugin reference](../../developer-guide/plugins/openstack.md).
