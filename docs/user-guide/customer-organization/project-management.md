# Project management

Create a project in your organization, change its details, and control what happens when it ends.

## Create a project

Organization owners create projects in their organizations; staff can create them anywhere. To add
a new project:

!!! note
    User must have an account in Waldur instance to create projects.

1. Open your organization and select the **Projects** tab.
2. Click **Add**.
3. Enter the **Project name**. It is required and appears in accounting data. Select an
   **Affiliation** if your organization uses them, then click **Create**.

    ![Create project dialog](../img/project-create-dialog.png)

    The administrator decides which other fields the dialog shows. Depending on the platform, it
    can also ask for:

    - **Project description** - A brief description about the project.
    - **OECD FoS code** - OECD science field code ([more info](https://joinup.ec.europa.eu/collection/eu-semantic-interoperability-catalogue/solution/field-science-and-technology-classification/about))
    - **Start date** - once reached, marks the date when prepared user invitations are sent out and triggers the processing of previously made resource orders.
    - **End date** – the day the project's resources are terminated, or the last day of the grace period if one is configured. Once they are all terminated, the project is removed. See [Start and end dates](start-and-end-dates.md).

!!! note
    Your Waldur administrator may enforce a project name convention (for example, a maximum length). If the name you enter does not meet the requirement, the form shows an error and the project is not created. See [Project name restrictions](../staff-users/project-name-restrictions.md).

## Find a project

Two lists show projects: **Projects** in the sidebar lists every project you can see, across
organizations, and an organization's **Projects** tab lists that organization's projects. Both
search by name, slug or UUID, and both offer the same filters:

- **Team member** - projects where the selected person holds a role.
- **Role** - narrows **Team member** to one role. Used on its own, it finds the projects where
  anyone holds that role, for example every project that has a manager.
- **Description** - projects whose description contains the text.
- **Staff notes** - projects whose staff notes contain the text. Only staff and support users see
  this filter, as only they can read staff notes.
- **Organization** - on the sidebar's **Projects** list only, to combine with the filters above.

Person and role filters search only the teams you may see. A role you hold yourself is always
found.

The **Team** column lists each member with their roles, for example
`Mari Tamm (Project manager)`. Up to three people are named; **+N more** opens the project's
**Team** tab with everyone. A dash means the project has no members, and **Not visible to you**
means you may see the project but not its team. The column is included in the export.

## Change a project's details

To change the project's details later, or to set those the creation dialog did not ask for, open
the project and select the **Edit** tab. **General** holds the name, start and end dates and
description.

![General settings on the project's Edit tab](../img/project-edit-general.png)

## End dates and resources

!!! note
    1. A resource's termination date cannot be later than the project's end date.
    2. A resource is terminated on its own termination date or on the project's termination day (end date plus any grace period), whichever comes first.
    3. Important: Setting any end date (either the project's or a resource's) only creates a termination request. The resource remains active in the project until the termination process is fully completed.

For worked examples, see [Start and end dates](start-and-end-dates.md).

## Grace period

A grace period adds extra days after the project's end date before resources are actually terminated. This gives project members time to back up data or request an extension.

Grace period can be configured at two levels:

- **Organization level** – applies to all projects in the organization by default.
- **Project level** – overrides the organization-level setting for a specific project.

### Setting the grace period

Staff users can set the grace period on the project's **Edit** tab under **General** settings. Enter the number of days in the **Grace period (days)** field.

Once a grace period is set, a **Resource termination date** row appears showing the actual date when resources will be terminated (end date + grace period days).

![Grace period on project manage page](../img/grace-period-manage.png)

### How it works

When a project has a grace period configured:

- The **project list** shows a badge next to the end date indicating the grace period (e.g., "+14d grace").

![Grace period badge in project list](../img/grace-period-badge.png)

- When the project's end date has passed but the grace period is still active, an **"In grace period"** badge appears.
- A warning bar is displayed at the top of the project pages showing the original end date, the resource termination date, and the number of days remaining.

![Grace period warning bar](../img/grace-period-warning-bar.png)

- Notification emails about project ending include grace period details when applicable.

### Resources during the grace period

From the first day after the project's end date, resources of offerings that support pausing are **paused** for the rest of the grace period. The pause is applied by a daily task that runs early in the morning (server time), so it takes effect on that first day. For providers that enforce the paused state, such as SLURM through the site agent, the paused resources no longer accept new work. Their data is kept until the grace period expires.

- The pause stays in place for the whole grace period, even if the resource's usage is within its limits.
- The resource page says why the resource is paused: **Resource paused: grace period**, with the date the grace period ends. If a usage or cost policy or staff paused it instead, the page names that reason.
- **Extending the project end date** (or removing it) lifts the pause automatically, unless the resource must stay paused for another reason, for example because its usage is over a limit or a cost policy requires it.
- Extending the end date does not lift a pause that staff set manually. On offerings with a SLURM usage policy, however, the policy lifts a manual pause once the resource's usage is below its limit.
- Offerings that disable the grace period are not paused: their resources are scheduled for termination on the project end date.

!!! warning
    Once the grace period expires (i.e., the resource termination date is reached), all project resources will be scheduled for termination, just as they would on the regular end date.

## Science domain { data-requires="feature:project.science_domain" }

If staff have configured a science-domain taxonomy and enabled the feature, every project can be tagged with one **Science domain** and one **Science sub-domain**. The tag helps with cross-project reporting and discovery.

!!! note
    If no domains have been created yet, or the feature is disabled by staff, the picker is hidden — both in the project create dialog and on the project metadata page.

### Tag at project creation

In the project create dialog, two selectors appear below the project name:

1. Pick a **Science domain**.
2. The **Science sub-domain** selector unlocks and lists only the sub-domains belonging to the chosen domain.

Both selectors are optional. Leaving them blank simply omits the tag.

![Science domain in the project create dialog](../img/science-domain-project-wizard.png)

### Change later from project metadata

To set or change the tag after creation:

1. Open the project and switch to the **Edit** tab.
2. Select **Metadata** in the tab strip.
3. Find the **Science domain** row (shown as `Domain > Sub-domain`, or a dash if unset).
4. Click the pencil icon, pick a domain and sub-domain, and confirm.

![Science domain on project metadata](../img/science-domain-project-metadata.png)

Only project managers, organization owners and staff can edit the tag.

## Order auto-approval

Orders can be auto-approved on the consumer side when their estimated monthly cost is at or below a configured limit, removing a manual step for predictable, low-value orders while keeping anything unusual under human review. A limit can be set for a single project, or once for the whole organization.

!!! note
    Only orders for plans whose components have predictable cost qualify. If the selected plan bills any component by usage, the order will always require manual review regardless of the configured limit. A limit-based plan qualifies even when the same offering also has a usage-based plan.

### Which rule applies

- A project with its **own rule** uses that rule, whether its limit is higher or lower than the organization's.
- A project rule that is **disabled** turns auto-approval off for that project, even when the organization has an enabled rule. Use it to opt a single project out.
- A project **without a rule** uses the **organization's rule**, if the organization has an enabled one.

### Configuring a project rule

1. Open the project and switch to the **Edit** tab.
2. Select **Order approval** in the tab strip.
3. Click **Configure** (or **Edit** if a rule already exists; **Set a project rule** when the organization's rule currently applies).
4. Toggle **Enable auto-approval** and enter the **Monthly cost limit** in the platform currency.
5. Click **Save**. The card immediately reflects the new state: a green **Enabled** badge, the configured limit, and an audit row showing who saved it and when.

The same dialog has a **Remove rule** action to delete the rule entirely; the project then follows the organization's rule again. To temporarily pause auto-approval without losing the configured limit, save the rule with the toggle off. The card shows a grey **Disabled** badge and keeps the limit for re-enabling later, and the project stays opted out of the organization's rule while it is disabled.

When the project has no rule of its own and the organization's rule applies, the card says **Organization's rule applies** and shows the organization's limit.

### Configuring an organization rule

An organization rule applies to every project of the organization that has no rule of its own, including projects created later.

1. Open the organization and switch to the **Edit** tab.
2. Select **Order approval**.
3. Click **Configure** (or **Edit** if a rule already exists).
4. Toggle **Enable auto-approval** and enter the **Monthly cost limit** in the platform currency.
5. Click **Save**.

The dialog has the same **Remove rule** action, and a rule saved with the toggle off is kept with its limit but approves nothing.

### Discovery from the project dashboard

The project dashboard's **Project cost** widget, shown to the project users the organization
shows costs to (see [Project cost visibility](../staff-users/organization-management.md#project-cost-visibility)), overlays the configured limit as a horizontal mark-line on the cost chart so members can see at a glance how the project's current spend compares to the auto-approval ceiling. Hovering the line shows the configured limit.

The widget's actions menu also exposes a **Manage order auto-approval** shortcut that jumps straight to the Order approval tab.

### What members see when placing an order

When a project member submits a new order through the marketplace, the deploy page's total card shows one of these notices, based on the order's estimated monthly cost and the rule that applies to the project:

- **Order will be auto-approved** — recurring monthly cost is at or below the limit and the selected plan has no usage-based components. The notice says whether the project or the organization limit applies. The order skips manual consumer review on submission.
- **Order will need consumer approval** — either the recurring monthly cost exceeds the limit, or the selected plan has usage-based components (in which case no rule applies).

Update orders use the same recurring monthly cost check as new orders.

Once the order is created, the orders list shows an **Auto-approved** badge next to the approver name for any order a rule approved; hovering the badge tells whether the project's or the organization's rule approved it. A filter is available to narrow the list to auto-approved orders only.

### Terminations

!!! warning
    **Terminate orders are always auto-approved while a rule is enabled, whatever its limit.** Terminating a resource removes future billing, so a termination counts as costing nothing and the cost check is always satisfied. With an organization rule, this applies in every project that has no rule of its own: once it is enabled, no termination in those projects waits for consumer review. A project can opt out with a disabled project rule.

### Permissions

The project's **Order approval** tab is visible to:

- **Project managers** and **organization owners** with the order-approval permission — full read/write access.
- **Staff** and **support** users — full read/write access. When a staff user without scope permission opens the edit dialog, a yellow warning banner reminds them they are configuring the rule on someone else's project.
- **Project members** without order-approval permission — tab is hidden, but they still see the mark-line on the cost chart (when the organization shows them project costs) and the notice on the deploy page so they know what to expect when they submit an order.

The organization's **Order approval** tab is visible to organization owners and others with the order-approval permission on the organization, and to staff and support. Approving orders in a single project is not enough to change the organization's rule. Project members can still see the organization's limit through the notice on the deploy page.

### After the person who set up a rule leaves

Who may set up or change a rule is checked when it is saved: you need the order-approval permission on the project or organization. A saved rule keeps working after the person who saved it leaves or loses that permission. Orders it approves still name that person as the approver. To stop it, an owner or another approver disables or removes the rule.
