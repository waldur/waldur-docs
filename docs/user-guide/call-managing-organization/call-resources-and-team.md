---
requires:
  - feature:marketplace.show_call_management_functionality
---

# Resources, role mapping and team

**Performed by:** Call manager

Three parts of a call's configuration decide what it hands out and who works on it: the
offerings on its **Resources** tab, the role mapping under **Allocation**, and the people on its
**Team** tab.

## Offerings

Define available resources on the **Resources** tab:

- **Add Offerings**: the **New offering** dialog walks through **Select offering** and
  **Configure request**, then submits the request to the offering's service provider
- Ensure all required offerings have been approved by service providers: the list shows each
  offering's **Offering name**, **Provider**, **State**, **Requested by**, **Approved by** and
  **Purchase order**, and a pending request reads *Waiting for* the provider
- Expand an offering to set what a proposal may request of each of its components: **Any
  amount**, **Fixed at**, **At least** or **Up to** an amount
- Offerings that require a purchase order pass that requirement on to the call — see [Purchase orders in calls](purchase-orders.md)

![Offerings configured for the call](../img/call_offerings_list.png)

What applicants can request from these offerings is narrowed further by the call's
[resource templates](application-form.md#resource-templates).

## Role mapping

Configure project role assignments under **Allocation → Role mapping**:

- **Proposal project role mappings**: Map each proposal role to corresponding project roles
- Map every proposal role whose holders should get access to the project. Mappings are not
  required — activation only warns with **No role mappings** — but without them projects
  allocated from approved proposals have nobody on them, not even the applicant
- Mappings can be added at any time, but apply only to proposals approved afterwards

![Role mappings: proposal roles to project roles](../img/scenario_role_mappings.png)

## Call team

![The Call team tab](../img/cm-call-team.png)

The **Team** tab grants the **Call manager**, **Call panel member** and **Call reviewer** roles
on the call. Its sub-tabs are **Users**, **Invitations** and **Team changes**. Granting the
**Call reviewer** role adds its holder to the call's reviewer pool as accepted; revoking it
declines their pool entry.

Expanding a call reviewer's row shows their reviewer profile to those who manage the call's
reviewer pool: its call managers and the call organisers of the managing organisation.

A panel member's row offers **Set as panel chair** and **Set as vice-chair**. Steps can name
the panel members, or the panel chair or vice-chair, as the role that completes or contributes to them (see
[Workflow configuration](workflow-configuration.md#per-step-settings)).

The reviewer pool itself is managed on the call's **Manage → Reviewer pool** tab. See
[Reviewer management](reviewer-management.md#reviewer-pool-management).

### Recording why a role was granted

Access to proposals often rests on something outside Waldur, such as an expert's signed contract.
**Add → Member** has an optional **Reason** field for it, for example "Contract EHPC-2026-123
signed on 2026-12-01". It is kept with the role only: the event log records the grant but not
its reason, since the reason can name a private arrangement.

!!! note
    The reason is on by default. An administrator can turn it off with the
    `marketplace.show_call_grant_reason` feature (see [Features](../../admin-guide/mastermind-configuration/features.md)).
    The dialog then has no **Reason** field and the team list no **Reason** column.

![Add member dialog with a contract as the reason](../img/cm-call-team-add-reason.png)

The **Reason** column of the call team shows it next to the role's expiration.

![Call team with the Reason column](../img/cm-call-team-reason.png)

A reason can name a private arrangement, so the full column is shown only to those who manage
the call team: staff, support, and holders of the call's team permission, such as the call
organisers of the managing organisation. Anyone else who can list the call's team sees only the
reason for their own role, and a dash for everyone else's.
