# Team management for staff

## Add organization members

### New user already has account in current Waldur instance

1. Open the organization in Waldur.
2. Select **Team** from the menu. The organization's members are listed under the **Active**
   tab, alongside **Invitations** and **Group invitations**.
3. Click **Add** and choose **Member** to open the **Add member** dialog.<br><br>

    ![Select organization](../img/add-org-member-1.png)<br><br>

4. Select correct user, set the role and expiration date if necessary.<br><br>

    ![Select organization](../img/add-org-member-2.png)<br><br>

5. Finally, click **Add role**.
6. User now will be added to the organization.<br><br>

## Finding users by role

Open **Support → User management → Users** to see every user of the portal
with the roles they hold.

### The Roles column

The **Roles** column lists each role a user holds as *Role · scope*, such as
*Call manager · HPC Call 2027* or *Project member · ACME / Climate model*: a
project is named together with its organization, since project names repeat
across organizations. The role name is visible in the cell, without hovering.
The roles are grouped by the type of their scope: organizations, projects,
calls, proposals and offerings first, then any other. Past four roles the cell
folds the rest behind **+N more**, and **Show less** folds them again.

An export of the table writes the same text, the groups named in front:
`Call: Call manager · A, Call reviewer · B; Organization: Organization owner · C`.

The column picker also offers a column per scope type: **Organization roles**,
**Project roles**, **Call roles**, **Proposal roles** and **Offering roles**,
each listing only the roles on that type of scope. **Call roles** and
**Proposal roles** are shown by default where calls are part of the portal:
with the **SERVICE_ACCESS_MODE** setting at `calls` or `both` (the default).
With `marketplace` they are hidden until chosen in the column picker. The
other three are hidden by default. A deployment that sets
[USER_TABLE_COLUMNS](../../admin-guide/mastermind-configuration/configuration-guide.md#user_table_columns)
shows the columns it names instead: `roles`, `organization_roles`,
`project_roles`, `call_roles`, `proposal_roles` and `offering_roles`. The ids
`organization_roles` and `project_roles` name the same columns as before.

### Filtering by role and scope

Two filters narrow the list:

- **Role** offers every active role of the portal, grouped by scope type. Pick
  one or more: the list shows users holding any of them on any scope.
- **Scope** searches calls, organizations, projects, proposals and offerings.
  Pick one: the list shows users holding a role on it.

Used together, they match the same grant: **Role** *Call reviewer* with
**Scope** *HPC Call 2027* lists the reviewers of that call, and not someone who
reviews another call and manages this one. Only active grants count: a revoked
or expired role is not matched. **Role** replaces the former organization role
and project role filters; the **Staff or support** filter is separate.

!!! note
    Panel chairs and vice-chairs, and rapporteurs and other evaluators of a
    single proposal, are not role grants. They do not appear in the Roles
    column and cannot be found with these filters; see the call's **Team** tab
    and the proposal's workflow instead.
