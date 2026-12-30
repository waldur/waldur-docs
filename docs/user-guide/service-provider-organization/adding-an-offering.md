---
mentions:
  - offering_type:VMware.VirtualMachine
---

# Offerings

To create a new Offering in the Marketplace, you need to:

- Assure that categories are configured in the Marketplace.
- Create at least one service provider.
- Create and activate a public offering.

Waldur supports a number of different types of service providers when creating a shared offering. A common way of
creating an offering is through a HomePort.

## OpenStack offering creation

1. Open the organization that will provide the offering and select its **Service provider**
   tab.

2. Select **Marketplace → Offerings** and click **Add**.

    ![Offerings of a service provider](../img/offering-list-provider.png)

3. In the dialog, enter the offering's name, select a category (for example **Private Clouds**)
   and the type **OpenStack tenant**, then click **Create**.

    ![New offering dialog with the OpenStack tenant type](../img/offering-new-openstack.png)

4. The offering opens on its **Edit** tab, as a draft. **General** holds the name and
   descriptions; the other tabs hold the integration, public information, order form inputs,
   roles and accounting.

    ![Edit tab of a new draft offering](../img/offering-edit-general.png)

5. For the OpenStack integration, select **Integration → Credentials** and fill in the
   parameters. Click the edit button on a row to change it.

    - **API URL** - Keystone authentication URL of the OpenStack deployment
    - **Authentication type** - a password or an application credential
    - **Domain name** - OpenStack domain name
    - **Username** - Tenant user username
    - **Password** - Tenant user password
    - **Tenant name** - OpenStack tenant name
    - **External network ID** - OpenStack external network UUID, used to assign floating IPs

    **Discover** opens a wizard that connects with the credentials, finds the infrastructure
    (external networks, flavors, volume types) and sets up provisioning and limits from it.

    ![Credentials of an OpenStack offering](../img/offering-openstack-credentials.png)

6. Once the credentials are saved, a **Synchronize** button appears next to them. After the
   synchronization, the **State** changes to **OK** if Waldur can reach OpenStack.

7. To adjust the accounting, select **Accounting**. It opens on the **Components** tab, where
   the default accounting components (Cores, RAM and Storage) are already defined.

    ![Accounting components of an OpenStack offering](../img/offering-openstack-accounting.png)

    To set their prices, switch to the **Plans** tab, open the actions menu of the plan and
    select **Edit prices**. A new offering has a free **Default** plan.

    ![Edit prices dialog of a plan](../img/offering-edit-prices.png)

8. When everything is ready, publish the offering with the button in the upper right corner.
   If your platform lets service providers manage their offerings, it reads **Activate**;
   otherwise it reads **Request publishing**, and staff review the offering before it becomes
   active.

### Provisioning configuration

The **Integration** → **Provisioning configuration** card groups options that change how instances and volumes are provisioned on the OpenStack backend. Most operators only need to touch a few of these; defaults are sensible.

The card is split into tabs — Filtering, Console access, Network, **Operations**, Limits, **Federated access**, IP mapping.

#### Config drive

The **Operations** tab includes a **Config drive enabled by default** toggle. A config drive is a small read-only disk attached to the instance at boot. Cloud-init reads metadata, the SSH key and any user-supplied start script from it, without going through the OpenStack metadata service on the network (`http://169.254.169.254`).

![Provisioning configuration Operations tab with the Config drive toggle](../img/openstack-config-drive-provider.png)

- Enable this when guests typically cannot reach the metadata service — for example, when tenant networks have no DHCP, or sit on an isolated segment.
- Leave it off when the metadata service is reachable, which is the usual case.

The toggle sets the **provider-wide default**. Users can override it per instance at order time (see [Config drive](../customer-organization/resource_management.md#config-drive) in the customer guide).

#### Federated access

The **Federated access** tab gives the members of a project their own access to the project's
tenants, with the identity they use to sign in to Waldur, for example in Horizon. It needs an
identity provider shared by Waldur and OpenStack, and Keystone configured for it. See
[Project members' own access to tenants](../../admin-guide/providers/openstack.md#project-members-own-access-to-tenants)
in the admin guide.

## SLURM offering creation

SLURM clusters are connected through the
[Waldur site agent](../../admin-guide/providers/site-agent/index.md), which runs next to the
cluster and keeps its accounts and usage in sync with Waldur. The offering is created in Waldur
first. Waldur can also hold the agent's configuration for the offering: see
[Configure a site agent from Waldur](site-agent-configuration.md).

1. Open the organization that will provide the offering, select its **Service provider** tab,
   then **Marketplace → Offerings**, and click **Add**.

    You can also start from the marketplace's list of offerings: click **Add** above the list
    and choose the service provider in the dialog. The button is shown to staff and to users who
    may create offerings for a service provider. When the list is filtered by an organization,
    the dialog opens on it.

2. In the dialog, enter the offering's name, select a category (for example **HPC**) and the type
   **Waldur site agent**, then click **Create**. The offering opens on its **Edit** tab.

    ![New offering dialog with the Waldur site agent type](../img/offering-new-site-agent.png)

    If staff have published offering templates, the dialog offers **Create from template**
    instead. See [Create a site agent offering from a template](#create-a-site-agent-offering-from-a-template).

3. Under **Public information → Endpoints**, add the access endpoints of the offering, for
   example SSH login nodes or web portals. Click **Add endpoint** and enter a name and a URL.

    ![Endpoints of an HPC offering](../img/offering-endpoints.png)

    Customers find the endpoints on their resource's page, under **Access resource**. Each
    endpoint opens the URL or copies it. For an `ssh://` URL this opens an SSH client if the
    browser is configured for it; this works out of the box on macOS and Linux and needs a
    default application on Windows.

    ![Access resource menu with the offering's endpoints](../img/resource-access-endpoints.png)


### Add components and plans, then activate

1. To add accounting components, select **Accounting** and click **Add component**. An accounting
   component is a measurable unit of a resource, for example CPU hours, GPU hours, storage or
   RAM.

    ![Accounting components of an HPC offering](../img/offering-hpc-components.png)

2. In the dialog, enter the component's display name, internal name and measured unit, and select
   the accounting type, which decides what is billed:

    - Usage-based - billing is applied according to the actual usage of the resource during the billing period defined in the accounting plan after the submission of a usage report;
    - Limit-based - billing is applied according to the requested/updated limits of a resource, actual usage can be below the limits and it is not the basis of the billing;
    - Fixed price - billing is applied according to the exact values defined by the service provider in the accounting plan, limits and usage are not the basis for the accounting;
    - One-time - billing is applied once on resource activation;
    - One-time on plan switch - billing is applied once on resource activation and everytime a plan has changed, using pricing of a new plan.

    ![Add component dialog](../img/offering-add-component.png)

3. To add a plan, switch to the **Plans** tab and click **Add plan**. Enter a name, select the
   billing period and enter a price for each component, or mark the plan as free. If you need to
   provide higher priority access to resources at different prices, create another offering for
   it.

    ![Add plan dialog with component prices](../img/offering-add-plan.png)

    To change prices later, open the plan's actions menu and select **Edit prices**.

    ![Actions menu of a plan](../img/offering-plan-actions.png)

4. When everything is ready, click **Activate** (or **Request publishing**) in the upper right
   corner to make the offering visible to everybody.

    ![Activate button on a draft offering](../img/offering-activate-button.png)

!!! tip
    To manage offerings as code, use the `offering` module of the `waldur.marketplace`
    [Ansible collection](../../integrator-guide/ansible/index.md).


### Create a site agent offering from a template

An offering template sets up a site agent offering in one go: its components, plans and prices,
the site agent configuration and the SLURM periodic usage policy. Staff publish the templates, see
[Offering templates](../staff-users/offering-templates.md).

1. Click **Add** in the offering list, then **Create from template** in the dialog.
2. **Template**: choose a published offering template.
3. **Basics**: enter the offering's name and category. If you did not start from a service
   provider's offering list, choose the service provider as well.
4. **Parameters**: fill in what the template asks for, such as the cluster's backend ID. A
   template without parameters asks for nothing here.
5. **Agent roles**: keep the backend the template uses for each role, choose another one, or
   **Off**. Under **Settings the chosen backends need**, enter the settings the template does not
   set and the chosen backends cannot run without.
6. **Review**: check the components, plans and prices and the agent configuration. Waldur checks
   the offering as the site agent would; errors must be resolved before the offering can be
   created, warnings may be intended.
7. Click **Create**. The offering is created as a draft, with the template's periodic usage
   policy if it has one.

![Agent roles step of the new offering from a template](../img/offering-from-template-agent-roles.png)

The offering keeps no link to the template: a later change of the template changes nothing in
it. To see where it differs from its template, see
[Compare with the offering template](site-agent-configuration.md#compare-with-the-offering-template).

Through the API this is
`POST /api/marketplace-offering-templates/<template UUID>/create_offering/` with the organization
in `customer`, the offering's `name` and `category`, and the parameter values in `parameters`.
`agent_roles` replaces the template's role backends, and `backend_settings` is merged over the
template's backend settings. Secrets are
refused there. Add `"dry_run": true` to check the offering and see its findings without creating
it. Creating an offering from a template needs the same permission as creating any offering.

## Configuring billing model per component

Waldur supports configuring the billing model for each component individually. The same OpenStack Tenant offering type can have different billing configurations depending on the use case:

- **Monthly billing** (default): Components use **Limit-based** accounting type. Customers are billed monthly based on their reserved limits (e.g., 4 cores × €1/core/month).
- **Prepaid billing**: Components use **One-time** accounting type with the **Pre-paid** option enabled. Customers pay upfront for the full duration (e.g., 4 cores × €1/core/month × 3 months = €12 total).

### Default: Limit-based (monthly billing)

By default, OpenStack Tenant offerings come with three built-in components — Cores, RAM, and Storage — all configured as **Limit-based** with monthly billing.

### Switching all components with "Switch modes"

The fastest way to switch between monthly and prepaid billing is the **Switch modes** dropdown on the Accounting → Components tab. It combines both billing mode and storage mode options in one menu:

![Components tab with Switch modes dropdown](../img/openstack-switch-modes-button.png)

Click **Switch modes** → **Billing mode** to open a dialog where you can select the billing model for all infrastructure components at once:

![Switch modes dropdown with Billing mode and Storage mode options](../img/openstack-switch-modes-dropdown.png)

After selecting "Prepaid (One-time)" and saving, all built-in components (Cores, RAM, Storage) switch to "One-time" (prepaid). Custom components like "Consultancy Hours" are not affected.

![All infrastructure components switched to One-time](../img/openstack-all-prepaid-result.png)

### Switching individual components

You can also configure each component individually:

1. Navigate to the offering's **Edit** → **Accounting** → **Components** tab.
2. Click the action menu (⋮) on the component you want to change and select **Edit**.
3. Change the **Accounting type** from "Limit-based" to **"One-time"**.
4. Enable the **Pre-paid component** toggle.
5. Optionally configure duration constraints (min/max duration, renewal settings).
6. Click **Save**.

This allows mixed configurations — for example, CPU and RAM as prepaid while Storage remains monthly.

One-time components also support **Min value** and **Max value** constraints, which limit the quantity a customer can order. These fields appear alongside the Pre-paid toggle in the component edit dialog.

![One-time component with min/max value fields](../img/one-time-component-min-max.png)

!!! note
    For prepaid offerings, the **Termination date** (end date) is required when ordering. The total upfront charge is calculated as `price × limit × months`.

### How billing works for each model

| Billing model | Invoice frequency | Formula | Limit changes |
|---------------|-------------------|---------|---------------|
| **Limit-based** (monthly) | Every month | `price × limit` per month | Adjusted on current month's invoice |
| **Usage-based** | Every month, as usage is polled | `price × accumulated usage` (for example core-hours) | Not applicable: quotas cap usage and are not billed |
| **One-time + prepaid** (upfront) | Once at creation | `price × limit × months` | Supplementary charge for `(new - old) × remaining months` |
| **Limit-based / Total** (one-time) | Once at creation | `price × limit` | Incremental charge for difference |

### Allowing fractional limits

By default a component limit is a whole number: a customer ordering storage can ask for
10 GB but not 10.5 GB. Some resources are naturally fractional — storage measured in TB,
GPU shares, a budget in currency — and rounding them up charges the customer for capacity
they did not ask for.

**Decimal places** on the component edit dialog controls this. Set it to 1 or 2 to let
customers request that many decimals; 0, the default, keeps the component whole-number only.

![Decimal places on the component edit dialog](../img/component-decimal-places.png)

The setting applies to the order form and to every later limit change: the input steps by
the matching amount (0.1 for one place, 0.01 for two), rejects a finer value, and the price
follows the fraction.

![Ordering fractional limits in the order form](../img/fractional-limit-order-form.png)

!!! note
    Precision is per component. One offering can price storage in tenths of a TB while
    keeping CPU cores whole, which is usually what you want — half a core is rarely
    meaningful.

Offering types whose backend maps a limit onto an integer quota refuse the setting
outright. OpenStack Tenant and VMware components, for example, reject anything above 0
decimal places with an explanatory error when you save.

#### Site agent offerings

A **Waldur site agent** offering is the exception. One offering type covers every backend
an agent can front — SLURM, Kubernetes, LiteLLM, Harbor and others — and they disagree
about fractions: a SLURM allocation must be whole numbers, an LLM budget must not be.

Waldur cannot decide that for you, so it does not refuse the setting. When the agent
reports a backend that stores whole numbers, the dialog warns you and leaves the choice in
your hands:

![Precision warning on a site agent offering](../img/component-decimal-places-advisory.png)

!!! warning
    Keeping a fractional precision on a backend that cannot hold one means the customer is
    **invoiced for the fraction they requested** while the backend receives the truncated
    value. Ordering 0.5 TB against a whole-number backend is paying for 0.5 TB and being
    granted 0.

    The warning appears only once the precision is above 0, and only when an agent has
    reported such a backend. Its absence is not a guarantee: if no agent has registered
    yet, Waldur has nothing to go on.

### Allowing only increases

Some limits stand for capacity that cannot safely be taken back once it is in use, such as
a storage volume or a quota a customer has filled. Turn on **Increase only** on the
component edit dialog to let customers raise the limit but never lower it.

![Increase only on the component edit dialog](../img/component-increase-only.png)

While it is on, a customer cannot lower the limit in any way: **Change limits**, a size
on the resource's **Options** tab, a renewal, a plan switch, editing a pending order,
moving the limit to another resource, or a limit change request. The forms use the current
limit as the smallest value and say why:

![Change limits refusing a lower storage value](../img/change-limits-increase-only.png)

A request that would still lower it, for example through the API, is refused with an
error naming the component, its current limit and the requested value. A request must
include every limit: leaving out an increase-only component counts as lowering it.

Service providers and staff can still lower the limit, so a reduction the customer agrees
with goes through you. Awards and proposal allocations, and limits reported by a site
agent, are not affected.

!!! note
    The setting applies to limit-based and pre-paid components. When a size is calculated
    from an order option (see [Calculating limits from one answer](#calculating-limits-from-one-answer)),
    turn it on for the calculated component: a new value that would lower it is refused.

## Offering a limit-based and a usage-based plan side by side

The accounting type on a component applies to every plan of the offering. To sell
the same OpenStack Tenant offering both as a reserved product and as a
pay-as-you-go product, give each plan its own **billing mode**. The mode
overrides how the built-in components (Cores, RAM, Storage and the per-volume-type
storage) are billed under that plan; custom components keep their own accounting
type.

1. Open the offering's **Edit** → **Accounting** → **Plans** tab and click **Add plan**.
2. Set **Billing mode** to one of:
    - **Inherit from components** (default): the built-in components are billed as
      configured on the Components tab.
    - **Limit-based (monthly)**: customers request cores, RAM and storage when
      ordering and are billed `price × limit` every month.
    - **Usage-based**: customers order without limits; the tenant starts with the
      backend's default quotas, and the plan bills accumulated consumption
      (core-hours, GB-hours) at the plan's prices. Adjust quotas with the
      resource's **Set quotas** action.
3. Enter the prices for each component. Under a usage-based plan the prices are per
   core-hour and per GB-hour.

![Plan form with the Billing mode selector](../img/plan-billing-mode-plan-form.png)

The Plans tab shows the mode of every plan, and customers see it next to each plan
name when ordering. A plan's billing mode cannot be changed while resources use the
plan.

![Plans tab listing a limit-based and a usage-based plan](../img/plan-billing-mode-plans-tab.png)

When a customer picks the usage-based plan, the order form shows no quota inputs:
each built-in component is listed with its per-unit price and the total reads
"Billed by usage".

![Order form with the usage-based plan selected](../img/plan-billing-mode-order-form.png)

The **Switch modes** dialog still rewrites the components, and it now applies the
same choice to every plan of the offering, so the switch changes what is billed
whatever mode the plans were on. Switching to **Prepaid** puts the plans back on
**Inherit from components**: prepaid is a property of the components, not a plan
mode, and inherit is what defers to them.

!!! note
    An offering whose built-in components are prepaid has no plan-level choice to
    make — every mode would bill those components per period instead of upfront —
    so the **Billing mode** selector is not shown on its plans. Move the offering
    off prepaid with **Switch modes** first.

### Switching between the two plans

Customers can move a resource between the plans with **Change plan** at any time.
Both plans must share the same billing period.

- **Limit-based → usage-based**: the limit fee is charged for the current billing
  period of the plan: a plan billed per month keeps the whole month's fee, a plan
  billed per day is charged for the days used. From the switch the resource is
  billed on consumption. Its quotas stay unchanged and only cap usage.
- **Usage-based → limit-based**: usage accrued before the switch is invoiced at
  the old plan's rates. From the switch the new plan bills the resource's current
  quotas as limits for its billing period (the whole month for a monthly plan,
  per day for a daily plan). The switch is refused until the provider has set
  quotas for cores, RAM and storage.

!!! note
    Limit items of a plan billed per month are not prorated by day: a tenant created
    or switched on the 20th is charged the full monthly fee, exactly as when it is
    terminated mid-month. Use a plan billed per day when day-level proration is wanted.

The change-plan dialog explains the consequence before the customer submits, the
order shows both plans with their billing modes, and the confirmation email
carries the same summary.

![Change plan dialog explaining the switch to usage-based billing](../img/plan-billing-mode-change-plan.png)

On the invoice the resource lists every plan it was billed with during the month,
and its lines are grouped under one header per plan with the period and subtotal,
so a month with a switch reads as one reserved block next to the usage block.
Switching back to a plan within the same month continues that plan's line rather
than charging its fee a second time.

![Invoice lines of a resource grouped by plan after a switch](../img/plan-billing-mode-invoice.png)

## Billing GPUs by the hour

An OpenStack Tenant offering can charge for the GPUs of its virtual machines by the hour, next to
the cores, RAM and storage of the VPC. Waldur reads the GPU model and count from the
`pci_passthrough:alias` property of each machine's flavor, for example `B200_180G:1`.

Three things are needed. With any of them missing, customers are not charged for GPUs:

1. **A component for each GPU model.** Open the offering's **Edit** → **Accounting** → **Components**
   tab and click **Add component**. Set **Internal name** to the alias name exactly as in the flavor
   (`B200_180G`, without the count), **Accounting type** to **Usage-based**, and **Measured unit** to
   `GPU-hours`. The **Display name** is what customers see on price lists and invoices.

    ![Adding a usage-based component for a GPU model](../img/openstack-gpu-component.png)

2. **A price in each plan.** On the **Plans** tab, open the plan's actions, choose **Edit prices**
   and enter the price of one GPU for one hour.

    ![Entering the price of a GPU-hour](../img/openstack-gpu-price.png)

3. **The switch.** Under **Integration** → **Provisioning configuration** → **Billing**, turn on
   **Bill GPUs by flavor**.

    ![Bill GPUs by flavor on the Billing tab](../img/openstack-gpu-switch.png)

Set the price on **every plan that VPCs are on**, archived plans included: on a plan without it, the
GPUs are free. While something is missing, **Some GPUs are not charged for** appears above the
offering's plans and in its integration settings. It names each GPU model without a usage-based
component, and the plans without a price. Hours used before the component exists are not charged later.

GPUs are charged for as long as a machine holds them, also while it is stopped, whatever
**Bill stopped instances** says. Customers stop the charge by deleting the machine, or when a
shelved machine is offloaded.

### Turning it on for existing VPCs

The component and the switch apply to every VPC of the offering at once, and nothing has to be done
on the VPCs themselves. The price is different: **a new price on a plan that is already in use
applies from the 1st of the next month**. Until then the plan's GPU price is 0. The GPU hours are
recorded, but they are not charged and do not show on the invoice. The offering's **Pricing** tab
says **No charge** for them, followed by the new price and the day it starts.

| | Price added to the current plan | VPC moved to a new plan |
|---|---|---|
| GPUs charged from | The 1st of the next month | The day of the move |
| Cores, RAM and storage | Charged as before | On a monthly limit-based plan, the full fee is charged **under both plans** in the month of the move |
| Who acts | Provider only | **Change plan** on each VPC |

Adding the price to the current plan is the better choice in most cases:

1. Tell customers the price and the date first.
2. Add the component, the price and the switch any day before the 1st.
3. Until the 1st, compare the GPU hours on the **Usage** tab of a few VPCs with what you expect.

!!! warning
    The **Change plan** dialog warns whoever makes the move about the second monthly fee. If GPUs
    have to be charged within the current month, agree with the customer how that fee is credited
    before the move.

### Add another GPU model

When you add flavors with a new GPU model, add a component and a price for it in the same way. On
plans in use its price also starts on the 1st of the next month. The fee for cores, RAM and storage
and the prices of the other models stay as they are, and nothing has to be done on the VPCs.

!!! warning
    A script that sets prices through the API (`update_prices`) has to send the prices of **all**
    components of the plan. A component left out of the request gets the price 0. **Edit prices**
    always sends all of them.

Customers can read [How VPCs and virtual machines are billed](../customer-organization/openstack-billing.md).

## Pausing or downscaling resources on usage limit

For offerings with **limit-based** components, Waldur can automatically restrict a resource once its reported usage reaches the component's limit for the current accounting period — pausing or downscaling the resource until usage drops back below the limit. Use this when a limit should act as a hard ceiling on consumption, not only as a billing basis.

### Prerequisites

- The offering has at least one **limit-based** component with a limit configured for an accounting period (monthly, quarterly, annual or total).
- Usage is reported against that component, either by the service provider or by the backend.

### Enabling it

1. Open the offering's **Edit** page and go to **Integration → Operations**, to the **Resource lifecycle** section.
2. Set **Action on usage limit** to one of:
    - **Pause** — the resource is paused when the limit is reached.
    - **Downscale** — the resource is downscaled when the limit is reached.
3. Leave the field empty to disable the behavior.
4. Click **Save**.

Pause and downscale are mutually exclusive — an offering uses at most one of them.

### How it behaves

- When the reported usage of any limit-based component reaches or exceeds its limit for the current period, the resource is automatically **paused** or **downscaled**, according to the offering setting.
- The restriction is **lifted automatically** when usage drops back below the limit — for example, when a new billing period resets the period's usage, or when the component's limit is raised.
- For the **Total** accounting period, usage accumulates over the whole life of the resource and never resets, so the restriction is lifted only if the limit is increased.
- The same setting acts on the [spending limits](../customer-organization/resource-spending-limits.md) customers set on **usage-based** components. A reached spending limit lifts when its period resets, or when the customer raises or clears it. An all-time spending limit never resets, so only raising or clearing it lifts the restriction.
- The feature toggles the same **Paused** / **Downscaled** state shown on the resource page. Only restrictions applied by this feature are lifted automatically — a resource paused manually, by a grace period, or by a cost and usage policy is left untouched.
- While the resource's project is in its [grace period](../customer-organization/project-management.md#grace-period), a pause is not lifted even when usage drops below the limit; it is lifted once the grace period no longer applies.

!!! note
    For provider backends that enforce these states (such as SLURM via the site agent), pausing blocks further usage and downscaling reduces the resource's share. For other backends the state is recorded and visible, but enforcement depends on the backend.

## Add custom components

Service providers can add custom accounting components to any offering alongside the built-in ones. This is useful for non-infrastructure services like consultancy hours, support packages, or training credits.

To add a custom component:

1. Navigate to the offering's **Edit** → **Accounting** → **Components** tab.
2. Click **Add component**.
3. Fill in:
    - **Internal name**: a machine-readable identifier (e.g., `consultancy_hours`)
    - **Display name**: shown to users (e.g., "Consultancy Hours")
    - **Measured unit**: the unit label (e.g., "hours")
    - **Accounting type**: select the billing model (e.g., "Limit-based" with "Maximum total" for one-time flat charges)
4. Click **Confirm**.

![Custom component added to OpenStack offering](../img/openstack-custom-component-added.png)

Custom components appear alongside built-in components in the order form and pricing views. They are billed according to their configured accounting type but are not pushed to the OpenStack backend as quotas.

!!! tip
    Use **Limit-based** with **Maximum total** period for one-time flat-rate services like consultancy hours. Use **One-time + Pre-paid** for subscription-based add-ons that scale with duration.

## Built-in components

Every offering has an **Accounting** tab with **Components** and **Plans**, and selecting **Accounting** opens **Components** first. Some offering types come with **built-in components** that their integration defines and relies on — for example Cores, RAM and Storage for OpenStack tenants, CPU, RAM and Disk for VMware virtual machines, and CPU, RAM and Storage hours for Rancher clusters. Other offering types start without components, and you add your own as described in [Add custom components](#add-custom-components).

Because the integration looks built-in components up by their internal name, they are protected:

- A built-in component cannot be removed — the **Delete** action is not offered for it.
- Its **Internal name** is read-only in the edit dialog.
- Everything else stays editable: display name, measured unit, accounting type, limits and article code. For OpenStack tenant offerings the display name and measured unit are fixed as well.

Custom components can be edited, including their internal name, and removed as long as no resource of the offering uses them. A custom component cannot take the internal name of a built-in one.

!!! note "Per-tenant Instance and Volume offerings"
    The OpenStack **Instance** and **Volume** offerings that Waldur creates for each tenant are child offerings of the tenant offering. They use the tenant offering's plans and components, so they have no **Accounting** tab of their own — manage prices and components on the tenant offering.

## Volume discounts

Service providers can configure volume discounts on a plan's components to reward
larger usage. A discount grants a percentage reduction on a component once the
customer's usage reaches a threshold, and is applied automatically when the
invoice is finalized.

### Configuring discounts

1. Navigate to the offering's **Edit** → **Accounting** → **Plans** tab.
2. Open a plan's **⋮** actions menu and choose **Edit discounts**.
3. For each component, build the discount and pick its scope, then save.

![Edit discounts dialog with the tier builder and scope selector](../img/volume-discount-tier-builder.png)

#### Tier builder

Add one or more **tiers** — each grants a percentage discount once usage reaches
a threshold (*when usage ≥ N → X % off*). Add several tiers for graduated
pricing; higher thresholds take precedence. Use the **Preview** field to check
the resulting discount for a sample usage. Leave a component with no tiers for no
discount.

#### Discount scope

Each component has a **Discount scope**:

- **Aggregated across the customer's resources** (default) — usage is summed
  across all of the customer's resources of the offering before the discount is
  applied, so consolidating usage can reach a higher tier.
- **Per resource** — each resource is discounted on its own usage independently.

#### Advanced formula

For discounts that are not simple tiers (for example a capped continuous
discount such as `MIN(20, usage / 100)`), switch to **Advanced: edit formula**
and enter a formula directly. The formula returns a percentage (clamped to
0–100) as a function of the usage bound to `usage`, and supports the functions
`MIN`, `MAX`, `LN`, `LOG10`, `FLOOR`, `CEIL`, `POW` and `ABS`.

### How discounts appear

Volume discounts are computed at invoice finalization, not at order time, so the
exact saving depends on the customer's actual usage for the month. On the
customer's invoice the discount appears as a separate negative line paired with
each discounted component — see
[volume discounts on invoices](../customer-organization/affiliate-earnings.md#volume-discounts-on-invoices).

!!! tip
    Discounts are configured per plan. When a customer has resources on
    different plans of the same offering, keep a component's discount consistent
    across the plans, since the aggregated discount uses one plan's formula for
    the whole offering component.

## Asking customers for order details

The questions a customer answers when ordering an offering are configured on the offering's **User input** tab. Each input has a type (for example **String**, **Integer**, **Boolean**, **Select**, **Select multiple options**, **Date**, **Network (CIDR)**, **IPsec VPN**, **Secret** or **Kubernetes Cluster Configuration**), a label, an optional help text, and can be marked required. Inputs on the **Resource options** tab work the same way, except that they cannot be marked required, and their values stay editable on the resource after it is created.

### Grouping inputs into steps

An offering with many inputs is easier to order when related questions are asked together. Each input has a **Group**, and the order form shows every group that holds inputs as its own step, in this order:

| Group | Typical inputs |
|---|---|
| **Main** | Name, purpose, anything that does not fit elsewhere |
| **Cluster / Compute** | The Kubernetes cluster, sizes, counts |
| **Networking** | Networks, VPNs, addresses |
| **Access configuration** | Who may log in, from where |
| **Storage & backups** | Volumes, backup schedules |
| **Add-ons** | Optional components, such as an ingress controller |
| **Credentials** | Secrets, keys, certificates |
| **Security & compliance** | Data classification, audit requirements |
| **Contacts & support** | Technical contacts, support level |
| **Billing & contract** | Cost centre, contract reference |
| **Advanced** | Settings most customers leave as they are |

An input without a group is in **Main**, so an offering whose inputs have none keeps a single step. In the API, the group is the option's `group` key: `main`, `compute`, `networking`, `access`, `storage`, `addons`, `credentials`, `security`, `support`, `billing` or `advanced`. A group whose inputs are all hidden by their **Show only when** rules gets no step until one of them applies. Pick the group in the input's **Add option** or edit dialog; the **Group** column of the **User input** tab shows each input's group. Within a group, the inputs keep their order in the list: see [Changing the order of inputs](#changing-the-order-of-inputs).

![The Group of an input in its edit dialog](../img/offering-option-group.png)

![Order form with a step per group of inputs](../img/order-form-option-groups.png)

The ticket of a request-based offering lists the inputs by group too: a text ticket with a heading per group once any answered input is outside **Main**, a [YAML ticket](#tickets-for-request-based-offerings) in group order.

Groups apply to the inputs a customer answers when ordering. Inputs on the **Resource options** tab, and the forms of calls for proposals, stay in one list.

### Changing the order of inputs

The **User input** tab lists the inputs the way the order form asks them: by group, in the order above, and within a group in the order the customer sees. A new input is added at the end of its group. To move an input, open its row's actions menu and choose **Move up** or **Move down**. An input moves only within its group; to put it in another step, change its **Group** instead.

![Move up and Move down in the actions menu of an input on the User input tab](../img/offering-option-move-actions.png)

The **Resource options** tab has the same actions, over one list, which is the order of the resource's **Options** tab.

An input with a **Show only when** rule must stay after the input the rule depends on (see [below](#showing-an-input-only-when-it-applies)). A move that would put it before that input is not offered: the action is disabled, and hovering the question mark next to it names the input in the way.

![Move up disabled for an input that must stay after the input its Show only when rule depends on](../img/offering-option-move-blocked.png)

The order form asks the inputs of each step in the order of the list:

![Order form asking DNS name before Public IP address after DNS name was moved up](../img/order-form-option-order.png)

An order's **User submitted fields** tab lists the answers in the same order, each under the input's current label with its key in the API below it.

![User submitted fields tab of an order listing the answers step by step under the input labels](../img/order-user-submitted-fields.png)

### Showing an input only when it applies

A follow-up question often only makes sense after a certain answer. Open the input in the **Add option** or edit dialog, and under **Show only when** click **Add rule**. The controlling input may be in another group. Put it in the same or an earlier group, so the customer answers it before reaching the input it controls.

1. Pick an earlier input. The controlling input must come before the dependent one in the list. Any input can control visibility except a **Component Sum** or a **Secret**. An earlier **Kubernetes Cluster Configuration** input also offers two of its own answers: **Longhorn installed** and **Topology**, listed as, for example, *Kubernetes cluster: Longhorn installed*.
2. Pick when the input is shown:
    - For a **Boolean**, **Select** or **Select multiple options** input, or **Longhorn installed** and **Topology**, pick the values that show it: **Checked** or **Unchecked** for a **Boolean** input or **Longhorn installed**, or one or more choices for a select or **Topology**. A **Boolean** input the customer has not ticked counts as unchecked, and so does a cluster without Longhorn. For **Select multiple options**, the input is shown when any of the picked choices is selected.
    - For any other input, such as a **Resource reference** or a **String**, the condition is **Has a value**: the input is shown once the customer has filled in the controlling one. For a **Resource reference**, that is once a resource is selected. An empty text or list counts as no value.

While the rule does not match, the input is hidden in the order form. A hidden input is never required, and a value it had is cleared and not stored with the order or the resource. Rules can be chained: when an input is hidden, inputs that depend on it are hidden too. **Remove rule** makes the input always visible again.

#### Asking for a cluster or a backup account only when it applies

To ask for a Kubernetes cluster only when the customer attaches the cluster to an existing project space, give the **Kubernetes Cluster Configuration** input the rule *Project space* **Has a value**, where *Project space* is an earlier **Resource reference** input. Until a resource is picked, the cluster settings are not shown and not required.

To ask which backups a customer wants and, for each of them, which storage account to use:

| Input | Type | Show only when |
|---|---|---|
| Kubernetes cluster | Kubernetes Cluster Configuration | — |
| etcd snapshots | Boolean | — |
| etcd snapshot storage account | Select: *Own account*, *Request a new account on behalf of the project* (required) | etcd snapshots is **Checked** |
| Velero backups | Boolean | — |
| Velero backup storage account | Select, same choices (required) | Velero backups is **Checked** |
| Longhorn backups | Boolean | Kubernetes cluster: Longhorn installed is **Checked** |
| Longhorn backup storage account | Select, same choices (required) | Longhorn backups is **Checked** |

A customer who ticks only **Velero backups** sees and must answer only the Velero account question, and is offered **Longhorn backups** only when they tick **Install Longhorn distributed storage** in the cluster input.

![Show only when rule on the Longhorn answer of a Kubernetes cluster input](../img/offering-option-visible-if-longhorn.png)

#### Changing inputs that rules use, and rules in the API

!!! note
    An input that another input's rule refers to cannot be deleted, and it cannot lose its type or a choice the rule uses. A **Kubernetes Cluster Configuration** input whose answers a rule uses cannot change its type either. Change or remove the rule first.

    Through the API a rule names the input's key in `field`, or, for an answer inside a cluster input, the input's key and the answer's key joined by a dot: `{"field": "k8s_cluster.install_longhorn", "values": [true]}`. Only `install_longhorn` and `topology` can be used this way.

### Checking what customers type

When your backend accepts only certain values, for example a DNS-safe name or a fixed-length code, give the input a validation pattern. The order form then checks the value while the customer types, and a wrong value is caught before the order is submitted instead of failing at provisioning.

**String** and **Text** inputs have these settings on the **Settings** step of the **Add option** or edit dialog:

- **Validation pattern** — a regular expression the whole value must match. You do not need `^` and `$`: a value that only contains a match is rejected.
- **Validation error message** — what the customer sees when the value does not match. Leave it empty to show the pattern itself, which few customers can read, so a message is recommended. It can only be set together with a pattern.

For example, a project slug of 3 to 31 lowercase letters, digits and dashes, starting with a letter:

- **Validation pattern**: `[a-z][a-z0-9-]{2,30}`
- **Validation error message**: *Lowercase letters, digits and dashes; 3–31 characters, starting with a letter.*

Some more patterns:

| Value | Pattern |
|---|---|
| Six digits | `[0-9]{6}` |
| Up to 20 letters, digits or underscores | `\w{1,20}` |
| Cost centre such as `CC-1234` | `CC-[0-9]{4}` |
| Email address on one domain | `[a-z0-9._-]+@example\.org` |

The pattern is checked in three places: in the order form, again by Waldur when the order is created, and whenever the value is changed later — when you edit the order while approving it, or when the customer changes a resource option. An empty value is not checked: mark the input required to make the customer enter one.

When you save the input, the pattern must be valid, at most 500 characters long, and match the input's default value, if it has one.

!!! tip "Writing patterns"
    - Use syntax that works in both Python and JavaScript, since both the browser and the server check the value. The editor rejects patterns the browser cannot use, such as named groups written the Python way, `(?P<name>…)`.
    - `\w`, `\d`, `\s` and `\b` match ASCII characters only: `\w` does not match `ä` or `é`. List such letters explicitly when you need them.
    - Spaces are part of the pattern and are not trimmed, and neither is the customer's value: a trailing space makes `[0-9]{6}` fail.
    - Keep patterns simple. A pattern whose checking takes too long is stopped, and the order is rejected with *Value could not be checked against the pattern in time. Please contact the service provider.* Nested repetition such as `(a+)+` is the usual cause.

#### Add a prefix or suffix, or change the case

The same step lets you rewrite the value before it is stored, so that customers do not have to type a fixed part themselves:

- **Prefix** and **Suffix** are added before and after what the customer types. A value that already starts with the prefix, or ends with the suffix, does not get it twice.
- **Change case** converts what the customer types to **Lower case** or **Upper case**. The prefix and suffix are kept as you wrote them.

The order form shows the stored value under the input, for example *Will be saved as `acme-logs`*. The validation pattern describes only the part the customer types, so it is checked before the prefix and suffix are added and before the case is changed. With a prefix of `acme-` and **Lower case**, the pattern `[a-z0-9-]+` rejects `Logs`; use `[A-Za-z0-9-]+` to let customers type in either case.

#### Requiring a unique value

Turn on **Unique across resources** on the first step of the dialog when no two resources of the offering may use the same value, for example a bucket or host name. It is available for **String**, **Text**, **Integer** and **Select** inputs. An order or a change that reuses a value is rejected with *This value is already used by another resource of this offering.*, shown next to the input.

A value stays taken until its resource is terminated, including while the resource is in an erred state, since it may still exist in your backend. Values held by pending orders count as taken too. This check runs when the order is submitted, not while the customer types.

### Asking for a Kubernetes cluster

The **Kubernetes Cluster Configuration** input lets the customer describe a cluster: Kubernetes version (unless you decide it), the OpenStack infrastructure of each site, node groups, inbound access rules and, if you allow them, egress rules. Its settings decide what the customer may choose:

- **Cluster topology**: how the controller nodes are placed.
- **Site infrastructure**: whether the customer picks the site of each datacenter and the VPC there is created with the order, whether you fix the sites, or whether the customer deploys into VPCs the project already has.
- **Controller Node Defaults**, **Load Balancer Defaults** and **Firewall Defaults**: the size of the controller nodes, and whether clusters get load balancer and firewall nodes and of what size.
- **Node Configuration**: whether the customer defines node groups, or only a number of workers on every site.
- **Worker Node Requirements**: the minimal and maximal vCPUs and RAM of a worker or combined worker + storage node; a maximum left empty sets no limit. The order form only offers flavors within them.
- **Kubernetes Version Configuration**: whether the customer picks the Kubernetes version (**Customers pick the Kubernetes version**, on by default), and the versions they can pick (**Available Kubernetes Versions**). Turn it off where something else decides the version, such as the [release](offering-releases.md) the order names; the order form then asks for no version.
- **Access rules**: whether customers may set public and administrative access rules.
- **Egress rules**: whether customers may restrict the outbound traffic of their clusters.

Waldur collects and checks the configuration and stores it with the order. Your automation builds the cluster from it, applying the access and egress rules too.

#### Cluster topology

**Cluster topology** decides how the controller nodes are placed:

- **Single site, 3 controllers** — one datacenter holds all three controllers.
- **Three sites, 1 controller each** — the cluster spans three datacenters.
- **Customer chooses** — the order form shows a **Cluster topology** selector with both layouts. Switching it keeps the version, access rules, Longhorn and load balancer choices, and resets the per-datacenter infrastructure and node groups.

When **Cluster topology** is left empty, the customer chooses. The upgrade that introduced this input converted the earlier **Single-Datacenter Kubernetes Configuration** and **Multi-Datacenter Kubernetes Configuration** inputs into it. Where such an input left **Cluster topology** empty, the upgrade set it to the layout the old input implied: one site or three sites. Orders that request a topology the offering does not allow, or the wrong number of datacenters for their topology, are rejected.

#### Where a cluster is deployed

**Site infrastructure** offers three ways:

- **Customer picks the site; the VPC is created with the order** (the default): the customer picks, for each datacenter, a **Site**, an OpenStack tenant offering, and your team creates a VPC there for the cluster.
- **Provider fixes the sites**: see below.
- **Customer picks one of the project's existing VPCs**: see [Deploy into the project's existing VPCs](#deploy-into-the-projects-existing-vpcs).

#### Fix the sites a cluster is deployed to

By default the customer picks, for each datacenter, an OpenStack tenant offering to deploy it to, and configures each datacenter's node groups separately. When your automation provisions the tenants itself, for example across three OpenStack clouds you run, set **Site infrastructure** to **Provider fixes the sites** and pick the sites for each layout that **Cluster topology** offers:

- **Single site, 3 controllers**: one **Site**.
- **Three sites, 1 controller each**: **Site 1**, **Site 2** and **Site 3**, three different offerings. The order matters: datacenter 1 of every cluster is deployed to site 1, and so on.

![Settings of a Kubernetes input with the sites fixed: one site for the single-site layout and three for the three-site layout](../img/offering-k8s-fixed-sites.png)

You can pick an **OpenStack tenant** offering that is active or paused and is either your own or one your organisation may order, such as an offering shared with it or with an organisation group it belongs to. Saving the input with any other offering, or with a missing or repeated site, is refused.

#### What customers see when you fix the sites

With the sites fixed, the customer in the order form:

- sees each datacenter's site as **Set by the service provider**, without a way to change it. The customer does not need access to the OpenStack offerings themselves.
- defines the node groups once, under **Node groups (all sites)**. Every site gets the same node groups, with the same number of nodes and disks, and the other datacenters list them read-only.
- picks each node group's flavor from the flavors every site has: the same flavor name with the same vCPUs and RAM on each site. Each site is then deployed with its own flavor of that name. Worker flavors outside your **Worker Node Requirements** are not offered.

![Order form with the sites set by the provider and the node groups defined once for all sites](../img/order-form-k8s-fixed-sites.png)

![Flavor picker offering only the flavors every site has that meet the worker minimums](../img/order-form-k8s-common-flavors.png)

A flavor counts only when Waldur knows it on every site, so a flavor you add in OpenStack is offered once Waldur has synchronised all the sites. A flavor name used twice on one site is left out, since it is not clear which one is meant.

!!! note
    Anyone who can see the Kubernetes offering can see the names of its sites and the flavors they share, including customers who cannot see the OpenStack offerings themselves.

#### Checks on orders for fixed sites

Besides checking the order form, Waldur checks a cluster on fixed sites when the order is submitted and whenever its configuration is changed later. It is refused when its datacenters are not on your sites in the order you set, when the node groups differ between sites, when a flavor is not that site's own or differs in size between sites, or when a worker flavor is outside the **Worker Node Requirements**.

#### Change the sites of an offering with running clusters

Changing the sites later does not move existing clusters. When a cluster's configuration is edited and it runs on other sites than you now offer, the form says so and keeps the cluster as it is. **Move to the current sites** switches it to your current sites. Its node groups are kept, and each keeps its flavor when the new sites share a flavor of that name; the others have to be picked again.

#### Deploy into the project's existing VPCs

When customers already have VPCs, set **Site infrastructure** to **Customer picks one of the project's existing VPCs**. For each datacenter the order form then asks for:

- **VPC**: one of the project's VPCs, that is, its OpenStack tenants in state OK. Each datacenter needs a different VPC. The VPC's site becomes the datacenter's site, and the flavors are listed from it.
- **Network** and **Subnet** (optional): an internal network of that VPC and one of its subnets, for the cluster's nodes.

![Order form asking for the project's VPC, network and subnet of a datacenter](../img/order-form-k8s-project-vpc.png)

Waldur checks the choice when the order is submitted, edited or approved:

- the VPC must belong to the order's project and be in state OK, and the network and subnet must be the VPC's;
- the VPC must have the **Instance** and **Volume** offerings Waldur creates for a VPC, as your team creates the nodes and their volumes through them;
- each node group's flavor must be one of the VPC's site, and worker and combined groups must be within the **Worker Node Requirements**.

It stores with the order the VPC's name and backend ID, its site, the network and subnet with the subnet's CIDR, and the VPC's **Instance** and **Volume** offerings. These are looked up by Waldur, never taken from the form.

!!! note
    A cluster in the project's VPCs can only be an order input: it cannot be added on the **Resource options** tab, and it cannot be requested in a call for proposals, as both lack the project the VPCs are checked against.

#### Node group profiles

Each node group has a profile:

- **Dedicated worker**: runs application pods and services only. Its flavor must be within the **Worker Node Requirements**.
- **Dedicated storage**: serves Longhorn distributed storage only, with a **Virtual SAN Disk** in addition to the data disk.
- **Combined worker + storage**: runs application pods and serves Longhorn storage on the same nodes. It meets the worker requirements, and has a worker's data disk and the virtual SAN disk.

The order form requires at least one dedicated worker or combined group in every datacenter, and, for a cluster with Longhorn, at least three storage or combined nodes in all. Waldur itself checks each group's profile, its virtual SAN disk and, where it picks the flavors, the worker requirements.

![Node group profiles in the Kubernetes order form](../img/order-form-k8s-node-profiles.png)

#### Workers per site

Node groups let the customer build each datacenter from dedicated worker, storage and combined groups. Many clusters need less: a number of workers and their size. For those, set **Node configuration** to **Workers per site**, with optional **Minimal workers per site** (1 when empty) and **Maximal workers per site** (up to 100; no limit when empty).

![Node configuration set to workers per site, with the bounds of the count](../img/offering-k8s-workers-per-site.png)

The order form then asks only for:

- **Workers per site**: one number used on every site. On a three-site cluster, 1 means three workers in all.
- **Worker flavor**: one flavor name, from the flavors every site of the cluster has with the same vCPUs and RAM, within your **Worker Node Requirements**. With sites the customer picks, the list appears once every site is picked.

![Order form asking for a number of workers per site and one flavor](../img/order-form-k8s-workers-per-site.png)

There are no node groups to define and no Longhorn. Waldur stores the cluster as one worker group per datacenter, with the same count, that site's own flavor of the picked name and your default worker disks, so the ticket and your automation read it as any other cluster. It also stores `node_configuration: workers_per_site`, so your automation can tell the two apart.

Waldur checks such an order on submission and on later changes: one worker group per datacenter, the same count within your bounds on every site, the same flavor name, and no Longhorn. Where the customer picks the sites, each must be an OpenStack tenant offering the organization may order, a different one for each datacenter, and each flavor must be that site's own and the same size on every site. On approval, Waldur checks the sites and flavors again, but not your bounds or **Worker Node Requirements**, which may have changed since the order was placed. An order in the other form than the offering asks for is refused.

If you change **Node configuration** while clusters exist, editing one of them shows a notice, and the customer switches it to the new form with **Switch to workers per site** or **Switch to node groups** before saving.

!!! note
    With sites the customer picks, a cluster of workers per site can only be an order input: it cannot be added on the **Resource options** tab or requested in a call for proposals, as both lack the organization Waldur checks the sites against.

#### Load balancer and firewall nodes

**Load Balancer Defaults** and **Firewall Defaults** work the same way. Each mode is one of:

- **Always included**: every cluster gets the nodes.
- **Customer chooses**: the order form shows **Include load balancer nodes** or **Include firewall nodes**.
- **Not offered**: no cluster gets them, and orders asking for them are refused.

A cluster gets one such node on a single site, or one on each of three sites, sized by the vCPUs, RAM, system disk and data or logs disk you set. The datacenter cards and the cluster totals include them, and the ticket shows `load_balancer` and, when firewall nodes are offered, `firewall`.

When a mode is left empty, load balancer nodes are always included and firewall nodes are not offered, so offerings from before firewall nodes behave as they did.

![Firewall Defaults with the customer choosing](../img/offering-k8s-firewall.png)

#### Cluster add-ons

Add-ons such as an ingress controller, kured for coordinated node reboots or Kubernetes audit logging are ordinary inputs next to the cluster input, so you add and remove them without changes to Waldur. For example:

| Input | Type | Show only when |
|---|---|---|
| Ingress controller | Select: *None*, *nginx*, *Traefik* | — |
| kured | Boolean | — |
| Kubernetes audit log | Boolean | — |
| Longhorn backups | Boolean | Kubernetes cluster: Longhorn installed is **Checked** |

Longhorn itself stays a choice inside the cluster input, as it depends on the cluster's storage nodes.

#### Access rules

A cluster's **Public access rules** and **Administrative access rules** let the customer list where inbound traffic may come from, for applications and for SSH and the Kubernetes API. Under **Access rules** in the input's settings, switch off **Customers may set public access rules** or **Customers may set administrative access rules** when your platform does not take them, for example when your own firewall decides. The order form then hides that kind, and orders with rules of it are refused. When an existing cluster with such rules is edited, the form shows them with a warning, and the customer removes them to save the cluster.

#### Egress rules

Egress rules let a customer restrict where a cluster may connect to. Under **Egress rules** in the input's settings:

- **Customers may set egress rules**: shows an **Egress rules** section in the order form. Without it, orders with egress rules are refused.
- **Allow domain name destinations**: lets customers list domain names as well as networks (CIDR). Enforcing domain rules needs a DNS-aware firewall or network policy.
- **Baseline destinations**: destinations every restricted cluster may always reach, for example your DNS servers or package mirror. Customers see them read-only.

A cluster without egress rules keeps unrestricted outbound traffic. Once it has at least one rule, outbound traffic is denied except to its rules and your baseline destinations. Baseline destinations on their own do not restrict a cluster.

Each rule has a name, a destination, an optional protocol (**TCP**, **UDP** or **ICMP**), an optional port range and a description:

- A network is written with its prefix, IPv4 or IPv6, for example `10.20.0.0/16` or `2001:db8::/32`.
- A domain is an exact name such as `registry.example.org`, or a wildcard such as `*.example.org`.
- Leaving the protocol and ports empty allows any traffic to the destination. Ports without a protocol mean those ports over TCP and UDP. ICMP takes no ports.

To let customers change the rules of a running cluster, add a **Kubernetes Egress Rules** input on the offering's **Resource options** tab. It works only on an offering with exactly one **Kubernetes Cluster Configuration** input, and follows that input's egress settings and baseline destinations.

Waldur only collects and checks the rules: your automation applies them, through security groups, network policy or an egress proxy. The **Public access rules** and **Administrative access rules** of the same input are inbound only.

### Asking for a network

A **Network (CIDR)** input asks the customer for an address range, for example the network a cluster or a tenant should use. On the **Settings** step you decide which networks are acceptable:

- **IP version**: IPv4, IPv6 or either.
- **Prefix length**: the smallest and largest prefix, for example `/16` to `/28`.
- **Allowed ranges**: the network must lie inside one of them, for example the private ranges `10.0.0.0/8`, `172.16.0.0/12` and `192.168.0.0/16`.
- **Excluded ranges**: the network must not overlap any of them, for example ranges your platform uses itself.
- **Customers may enter several networks**: the customer enters a list instead of one network, up to the number you set. Networks in the list must not overlap each other.

![Settings of a network input: IPv4, prefix /16 to /28, inside the private ranges](../img/offering-cidr-settings.png)

The order form summarises these rules under the input and checks the value as the customer types. A network must be written with its prefix. An address with host bits set is refused with a suggestion, for example *10.0.0.5/24 has host bits set. Did you mean 10.0.0.0/24?*. Waldur checks the value again when the order is created and when the customer changes it later, and stores it normalised.

![Order form refusing 10.0.0.5/24 and suggesting 10.0.0.0/24](../img/order-form-cidr-error.png)

### Asking for a site-to-site VPN

An **IPsec VPN** input collects what you need to set up an IPsec tunnel between the customer's network and yours. The order form shows your end of the tunnel read-only, and asks for the customer's end:

- **Peer gateway public IP**: the public address of the customer's VPN gateway. Private, loopback, link-local, multicast and shared (CGNAT) addresses are refused unless you allow private peers.
- **Peer ID**: optional, the IKE identity of the gateway if it is not its address.
- **Remote subnets**: the networks behind the customer's gateway, checked like a network input. They must not overlap your subnets, nor any network input you name.
- **IKE version**: shown only when you allow IKEv1.
- **Advanced: IKE and IPsec proposals**: encryption, integrity, Diffie-Hellman group and lifetime of phase 1 (IKE) and phase 2 (IPsec). It starts from your defaults, so most customers leave it closed.
- **Dead peer detection**: optional.

![Order form with the provider's end of the tunnel and the customer's gateway and subnets](../img/order-form-ipsec.png)

On the **Settings** step you set:

- whether IKEv1 and private peer addresses are allowed;
- your end of the tunnel: your gateway's public address and your subnets. Leave them empty when they are only known after provisioning; you can set them per resource later;
- the rules for the customer's subnets, like those of a network input, and which network inputs they must not overlap;
- for each phase, the allowed encryption algorithms, integrity algorithms and groups, the shortest and longest lifetime, and the defaults.

![Settings of an IPsec VPN input: the customer's gateway, your end of the tunnel and the rules for the customer's subnets](../img/offering-ipsec-settings.png)

Your end of a particular tunnel is set per resource through the API (`update_options_direct`), for example by your site agent once the tunnel exists. Customers cannot change it.

The input holds no pre-shared key. Add a **Secret** input next to it for that.

### Asking for a secret

A **Secret** input holds a value that must not be shown with the other answers, such as a VPN pre-shared key, an API token or a kubeconfig. Its value is stored encrypted. It never appears in the order or resource details, which only show whether it is set.

On the **Settings** step you set:

- **Who sets it**: the customer enters it, or you or your site agent set it after provisioning.
- **Customers may reveal it**: whether users who may reveal the resource's API keys can read the value back. It starts on for a secret you set and off for one the customer enters.
- **Shortest length** and **Longest length**.
- **Several lines**: for a PEM key or a kubeconfig. The customer gets a text area, and line breaks are allowed.

![Settings of a secret input entered by the customer, 8 to 255 characters](../img/offering-secret-settings.png)

A secret input cannot have a default value.

When the customer enters the secret, the order form shows a masked field. Afterwards the resource's **Options** tab shows *Set* with the date it last changed, and a **Replace** button. When you set it, the customer sees it as not set until you do, and can **Reveal** it if you allow that.

![Resource options with the VPN summary and the pre-shared key shown as set](../img/resource-options-vpn-secret.png)

You set and read secrets on the resource's **Secrets** tab in your provider view, whoever set them. Every change and every read is recorded in the resource's events.

![Provider view of a resource's Secrets tab with Replace and Reveal](../img/provider-resource-secrets.png)

### Kubernetes egress rules

Customers can restrict where a cluster may connect to. The rules are collected and checked by Waldur; your own automation applies them to the cluster, so turn this on only once it does.

In the Kubernetes input's settings, under **Egress rules**:

- **Customers may set egress rules** adds an **Egress rules** table to the order form's **Security configuration**.
- **Allow domain name destinations** lets customers list domain names, such as `registry.example.com` or `*.example.com`, besides networks (CIDR). Leave it off unless your firewall or network policy can enforce rules by name.
- **Baseline destinations** are reached by every restricted cluster, for example DNS, NTP, container registries and OS mirrors. Customers see them read-only.

![Egress rules settings of a Kubernetes input with a DNS baseline destination](../img/offering-k8s-egress-settings.png)

A cluster ordered without egress rules keeps unrestricted outbound traffic. As soon as a customer adds a rule, outbound traffic is denied except to the customer's destinations and the baseline ones. Each rule names a network, written with its prefix length such as `10.20.0.0/16`, or a domain. Protocol and ports are optional: leaving both empty allows any traffic to that destination, and ports without a protocol cover TCP and UDP.

![Egress rules in the order form: the provider's baseline destinations and one customer rule](../img/offering-k8s-egress-order-form.png)

To let customers change the rules of an existing cluster, add a **Kubernetes Egress Rules** input on the **Resource options** tab. It is offered when the offering has exactly one Kubernetes input and follows that input's egress settings. Each cluster starts with the rules it was ordered with, including clusters created before the input was added. Changes appear on the resource's **Options** tab, or as an update order when the offering creates orders for option changes. If you later turn egress rules off, customers can still see and remove the rules a cluster has, but not add new ones.

The **Public access rules** and **Administrative access rules** tables cover inbound traffic only.

!!! warning "Outbound rows from before egress rules"
    Rows marked as outbound in those tables before egress rules existed were moved to the cluster's egress rules, and egress rules were turned on for the offerings that had them. Such a cluster now counts as restricted to those destinations and your baseline ones. Check what your automation will apply to these clusters when you upgrade.

### Requiring an existing resource

A **Resource reference** input lets the customer pick resources they already have of your other offerings, for example the platform an add-on runs on. Made required, it allows ordering the offering only by a customer who has such a resource. In the input's settings, under **Referenced resources**:

- **Offerings**: one or more of your own offerings whose resources count.
- **Where the resources must be**: **The order's project** (the default), or **Any project of the customer's organization**.
- **Resource states that count**: **OK** unless you choose others, such as **Creating** to allow ordering right after the referenced resource was ordered.
- **Minimal resources to select** and **Maximal resources to select**: one resource unless you allow more.

![Settings of a resource reference input](../img/offering-resource-reference.png)

In the order form the customer picks from their resources of those offerings, in the order's project or organization and in an allowed state. An organization-wide input lists only the resources of projects the customer can see. When there is none, the input names the offerings needed and links to them, and a required input stops the order.

![Order form asking for an existing resource](../img/order-form-resource-reference.png)

![Order form of a project without such a resource](../img/order-form-resource-reference-missing.png)

Waldur checks the picked resources when the order is placed or edited, when you approve it, and when the input is a resource option whose value changes. It stores each with its name, offering and project, which the ticket lists. A reference that has not changed is not checked again, so a referenced resource that later fails or is terminated does not block other changes; it is your automation's to handle, as Waldur does not tie the two resources together.

!!! note
    A resource reference cannot be requested in a call for proposals, which has no project to check it against, and it does not work in offerings synchronised from another Waldur.

### Calculating limits from one answer

Some offerings are billed for several limit components that the customer should not have to size one by one. A managed database, for example, may be billed for primary data, primary write-ahead log (WAL), replica data, replica WAL and a daily full backup, while the customer only knows how much data they want to store. Two input types derive such limits from a single answer:

- **Component Formula** asks the customer for one number and sets each chosen limit component to a formula of it.
- **Component Sum** sets a limit component to the sum of other limit components, for example a backup that covers all storage.

The calculated limits are priced like any other limit: the customer sees the quantities and the price before ordering, and the provider is billed for exactly what the form showed. The customer cannot edit them directly.

![User input tab with a Component Formula and a Component Sum input](../img/offering-formula-user-input.png)

The type picker describes each component type when you add an input:

![Type picker describing Component Multiplier, Component Formula and Component Sum](../img/offering-option-type-picker.png)

#### Setting up a Component Formula

1. On the **User input** tab click **Add**, enter the display name the customer will see (for example *Database storage (GB)*) and pick **Component Formula**.
2. On the **Settings** step, set the smallest and largest value the customer may enter.
3. Under **Calculated components**, add a row per limit component and write its formula. A formula may use `input` (the value entered), numbers such as `2` or `0.25`, `+ - * /` and parentheses, for example `input * 2 * 0.25`. Other names and functions are not accepted, and an invalid formula is flagged before you save.

![Settings of a Component Formula with a formula per storage component](../img/offering-component-formula-settings.png)

Results are rounded up to the precision of each component, so a whole-number component calculated as 166.5 becomes 167.

#### Setting up a Component Sum

Add an input of type **Component Sum**. On the **Settings** step pick the **Total component** and the **Components to add up**. These can be components the customer enters, components calculated by a formula, or other sums; the total cannot include itself.

![Settings of a Component Sum adding up the four storage components](../img/offering-component-sum-settings.png)

#### What the customer sees

The order form shows the calculated quantities under the input, and the plan table and order summary price them as the customer types:

![Order form with 200 GB entered, the calculated storage components and a total of €120 per month](../img/order-form-component-formula.png)

Only limit-based components can be calculated. While an input refers to a component, the component cannot be removed, renamed or switched to another billing type on the **Accounting** tab.

#### Letting customers change the value later

To let customers change the number after ordering, for example to grow the database, add it as a resource option too. On the **Resource options** tab click **Add**, pick **Component Formula** and, under **Order option**, the order input it belongs to. It has no settings of its own: the formulas and the smallest and largest values of the order input apply.

![Resource option paired with the Database storage order input](../img/offering-formula-resource-option.png)

The ordered value is then shown on the resource's **Options** tab, where customers can change it. A change is always submitted as an order carrying the new value and the recalculated limits, so it is priced, approved and provisioned like any limit change — see [Changing a calculated size](../customer-organization/resource_management.md#changing-a-calculated-size). A provider who changes the value while approving the order changes the limits and price with it.

!!! note
    A Component Sum cannot be a resource option: it follows the components it adds up.

To stop customers from shrinking or removing such a size, turn on **Increase only** on the calculated component — see [Allowing only increases](#allowing-only-increases).

## Tickets for request-based offerings

Orders for a request-based offering are handed to your service desk as a ticket. The **Ticket description format** in the offering's provisioning settings decides how the ticket for a new order describes it; tickets for changes, renewals and terminations stay as text:

- **Text: one line per option** (the default): a line per order input, followed by the order's details.
- **YAML: the whole request as one document**: one YAML document that your team or your automation can read as a whole. Its keys are `order`, `resource`, `customer` (the ordering organization, with its slug and registration code) and `project`, `offering`, `plan` with its components, `created_by`, the start and end dates when set, `proposal` and `project_team` where they apply, `limits`, `cost`, and `options`, every input by its key.

![Ticket description format in a request-based offering's provisioning settings](../img/offering-ticket-description-format.png)

In the YAML document, each datacenter of a Kubernetes cluster names its site with the site's provider and a link, and lists the project's VPCs on that site with the Instance and Volume offerings of each, or, for a cluster ordered into existing VPCs, the VPC, network and subnet picked. For example:

```yaml
options:
  k8s_cluster:
    topology: 3-datacenter
    datacenters:
    - id: datacenter-1
      name: Datacenter 1
      openstack_infrastructure:
        uuid: 0dde0a92172849308f4e6a55fe4d820e
        name: Site 1
        provider: Cloud provider
        url: https://portal.example.com/marketplace-public-offering/0dde0a92172849308f4e6a55fe4d820e/
      vpc:
        uuid: d7c5ce3d54d34efa85a8770a2fa67987
        name: project-vpc-1
        backend_id: 8f3c0e21a7d94b6e9d0c
      network:
        uuid: b9d381db4fa44766831ea77abd2deef8
        name: project-net-1
      subnet:
        uuid: 27d5d9b3fa2444e0a076118b6df4d6ef
        name: project-subnet-1
        cidr: 10.11.0.0/24
      instance_offering:
        uuid: 25bf7758f7ca44198e7b394e2d8903c9
        name: Virtual machine in project-vpc-1
      volume_offering:
        uuid: 116868dd46ff4a34b37aa6ad0f56b8e7
        name: Volume in project-vpc-1
      node_groups:
      - id: dc1-combined-1
        type: combined
        node_count: 1
  ingress_controller: Traefik
  kured: true
```

With either format, Waldur no longer turns dashes and quotes into typographic ones, so a slug such as `acme--2` reaches the ticket as written, and the ticket links to the order in the syntax of your service desk. In the YAML format the whole document is a preformatted block, so every value appears exactly as typed.

## Offering management

The offering's state is changed from its **Edit** tab. The button in the top-right corner shows the next step for the current state:

- **Activate** (draft offering) — publishes the offering in the marketplace. When service providers may not manage the offering lifecycle themselves, the button reads **Request publishing** and sends the request to staff.
- **Pause** (active offering) — temporarily unpublishes the offering, for example if the service is down for a longer maintenance.
- **Resume** (paused offering) — publishes the offering again.

![Pause button on the offering Edit tab](../img/offering-pause-button.png)

The other lifecycle actions are in the **Actions** menu next to that button:

- **Set to draft** — returns the offering to draft so it can be edited before publishing it again. Shown as **Request editing** when the change needs staff approval.
- **Make unavailable** — marks the offering as down. The dialog lists the affected resources and takes an optional reason, which is shown to users. An unavailable offering can be restored later from the same place.
- **Archive** — retires an offering that is not needed anymore. An archived offering can be returned to draft with the button in the top-right corner.
- **Delete** — removes the offering permanently. Staff can delete any offering; service providers can delete only a draft offering that has no resources.

![Offering Actions menu with the lifecycle actions](../img/offering-actions-menu.png)

!!! note
    The lifecycle actions are shown only on the **Edit** tab. **Make unavailable** and **Delete** are available to service providers only when `ALLOW_SERVICE_PROVIDER_OFFERING_MANAGEMENT` is enabled; otherwise they are staff-only.

## Restricting who can see and order an offering

By default a shared offering is visible to everyone in the marketplace catalog. You can restrict an offering so that only users holding specific **project or organization roles** can see and order it.

Open the offering's edit page and go to **Integration → Operations → Orders & approval**. In the **Restrict to roles** field, select one or more roles (for example *Project manager* and *Project administrator*).

![Restrict to roles field](../img/offering-restrict-to-roles.png)

The dropdown lists both project roles and organization roles, so you can combine them (for example *Organization owner* and *Project manager*):

![Selecting roles to restrict the offering](../img/offering-restrict-to-roles-dropdown.png)

When the field is set:

- The offering is **hidden from the marketplace catalog** for users who do not hold one of the selected roles. Existing consumers who already have resources from the offering keep access to it.
- Only users holding one of the selected roles **in the target project or its organization** can create an order for it. Other users get a "restricted to designated project roles" error.
- When the offering is opened from the marketplace, the order form's **organization** and **project** selectors only list the organizations and projects where the user holds one of the required roles, so a user cannot accidentally order into a project where they lack access.
- Staff and support users are not affected and can always see and order the offering.

!!! note
    This setting controls **visibility and ordering** only. Whether a user's order skips consumer-side approval depends on whether their role has the order-approval permission — it is not granted by this restriction. Provider-side review continues to follow the offering's type.

Leave the field empty to remove the restriction and make the offering available to everyone again.

## Embedding images in the offering description { data-requires="feature:marketplace.allow_display_of_images_in_markdown" }

The **Description** and **Full description** fields use a rich Markdown editor. When image support is enabled, you can embed images directly into these descriptions — for example, an architecture diagram or a screenshot of the service.

!!! note
    This feature must be enabled by the platform administrator. Image embedding becomes available only when the `allow_display_of_images_in_markdown` feature is turned on, and uploading from your device additionally requires the `ENABLE_MARKDOWN_IMAGE_UPLOAD` setting. Uploaded images are limited to the size configured in `MARKDOWN_IMAGE_MAX_SIZE_MB` (5 MB by default).

To add an image:

1. On the offering's **Edit** page, find the **Description** or **Full description** field and click its **Edit** button.
2. In the editor toolbar, click the **Insert image** button.

    ![Markdown editor with the Insert image button](../img/offering-description-image-toolbar.png)

3. In the dialog, either choose a file from your device to upload, or paste an image URL. Optionally fill in the **Alt** and **Title** fields, then click **Save**.

    ![Upload an image dialog](../img/offering-description-image-upload-dialog.png)

4. The image is uploaded and embedded in the description. Click **Update** to save your changes to the offering.

    ![Image embedded in the description editor](../img/offering-description-image-embedded.png)

!!! warning
    Images are uploaded to the platform's media storage as soon as you add them, before you save the offering. Keep image sizes reasonable to stay within the configured upload limit.

## Description length limit

Short **description** fields are limited to **4,096 characters**. The limit applies to the offering description, plan descriptions, project descriptions and call descriptions. It is a fixed limit built into Waldur — it is not a deployment setting, and cannot be raised by configuration.

Long-form fields are not affected: the offering's **Full description** and **Vendor details** have no length limit, so a description that has outgrown 4,096 characters usually belongs in Full description instead. Both fields sit next to each other on the offering's **Edit → Public information → Basic info** panel:

![Description and Full description on the offering edit page](../img/offering-description-fields.png)

!!! note "HTML escaping counts toward the limit"
    Descriptions are sanitised before they are stored, which escapes the characters `&`, `<` and `>` into their HTML entities (`&` becomes `&amp;`, five characters instead of one). The **escaped** text is what has to fit within 4,096 characters.

    Text containing many such characters therefore reaches the limit sooner than its visible length suggests — a bibliography full of `&` can be rejected at around 4,000 characters. When this happens, Waldur says the value is too long after sanitisation, so the message can be told apart from an ordinary over-length description.

## Configuring Getting Started Templates

When setting up an offering, you can configure a "Getting Started" guide that will be shown to users after they provision a resource. This guide supports dynamic variables that are automatically replaced with actual resource values.

### Available Template Variables

- `{resource_name}` - The name of the resource
- `{resource_username}` - The username associated with the resource
- `{backend_id}` - The backend identifier (e.g., SLURM account name)
- `{backend_metadata_key}` - Any metadata fields from the backend (e.g., `{backend_metadata_state}`)
- `{options_key}` - Any custom options set for the resource (e.g., `{options_custom_field}`)

### Example Template

For SLURM allocations, you might want to create a comprehensive guide like this:

```markdown
# Getting Started with your SLURM Allocation

Welcome to your new SLURM allocation. Here are your access details:

- Account name: {backend_id}
- Username: {resource_username}
- Resource name: {resource_name}

## Status

Current state: {backend_metadata_state}
```

To configure this template:

1. Go to your offering's page
2. Select "Edit" from the top menu
3. Scroll down and find the "Getting started instructions" and click the "Edit" button
4. Enter your desired template information using the variables above
5. Save the changes

The template will be rendered with retreived values when users access their resources.

## Service offering configuration guide

### Overview

This guide provides a structured approach for integrators to define an Offering. Offerings represent services, resources, or products made available through the platform.

### General information

The General Information section defines the core attributes of an offering, including its identity, accessibility, and governance policies.

#### Required fields

- **Name** – The title of the offering, displayed across the platform
- **Description** – A concise summary outlining the offering's purpose (limited to 4,096 characters — see [Description length limit](#description-length-limit))
- **Full description** – A detailed explanation, including technical aspects and potential use cases (no length limit)
- **Terms of service** – Any contractual obligations or usage restrictions
- **Privacy policy link** – URL linking to the privacy policy
- **Terms of service link** – URL linking to the terms of service
- **Access URL** – The main entry point for users to access the offering
- **Slug** – A unique identifier used in URLs (readonly)
- **Location** – The geographical or virtual location of the offering
- **Access policies** – Defines access control rules and user eligibility
- **Logo** – A graphical representation of the offering
- **Getting started instructions** – Guidelines on how users can begin using the offering

### Public information

The Public Information section ensures visibility and accessibility for end users. It includes Endpoints, Categories, and Images.

#### Endpoints

Endpoints provide connectivity to the offering's services. Each endpoint requires:

- **Name** – A human-readable identifier for the endpoint
- **URL** – The direct link to access the service

#### Images

Images provide visual representation and marketing appeal. Each image requires:

- **Name** – A descriptive title
- **Description** – A brief explanation of the image content
- **Attached image file** – The image file itself
