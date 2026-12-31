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
- Expand an offering to choose the **Request questions** asked on each request for it — see
  below
- Expand an offering to allow **One request per proposal** — see
  [One request per proposal](#one-request-per-proposal)
- Expand an offering to make it **Optional to accept** — see
  [Offerings an applicant may decline](#offerings-an-applicant-may-decline)

![Offerings configured for the call](../img/call_offerings_list.png)

What applicants can request from these offerings is narrowed further by the call's
[resource templates](application-form.md#resource-templates).

### Questions on each resource request

An offering can ask its own questions on every resource request for it, such as the
partition, node hours or wall-clock time a request needs. The questions come from a
**resource request form**, a checklist of type *Resource request form* created under
**Administration → Compliance → Checklists** (see
[Request questions per offering](checklists-and-forms.md#request-questions-per-offering)).

1. On the **Resources** tab, expand the offering.
2. Under **Request questions**, pick a form from those of the call's organization and the
   shared ones. Clear the field to ask nothing.

The **Request questions** column of the offerings list shows each offering's form. The form
can be chosen for an offering in any state, including once the provider has accepted it,
but it cannot be changed once a proposal has requested the offering: saving another form,
or clearing it, is then refused with *Proposals have already requested this offering: its
request checklist can no longer change.*

Applicants answer the questions on each request, and cannot submit the proposal while a
required one is unanswered. Reviewers, and the offering's team on a per-offering
assessment, read the answers in the request's row on the proposal page.

### One request per proposal

A proposal may request the same offering several times, for example with different
amounts, and each request becomes a resource of its own when the proposal is granted.
Where a project should get one, such as a single storage allocation, limit the offering:

1. On the **Resources** tab, expand the offering.
2. Click the edit button beside **One request per proposal**, switch it on and **Confirm**.

![An offering limited to one request per proposal](../img/call-offering-single-request.png)

Applicants can then request the offering once, also when several resource templates use
it, and the award holds at most one item on it. Other offerings are not affected.

The setting can be changed in any state of the offering. Switching it on is refused while
a draft proposal holds several requests for the offering: ask its applicant to keep one,
then try again. Proposals already submitted with several requests keep them, and can
still be granted.

### Offerings an applicant may decline

Some offerings are offered alongside the resources rather than as part of them, such as
support or training. Mark such an offering **Optional to accept** and an applicant who
accepts the award may decline what is awarded on it, while keeping the rest of the
award (see [Declining optional items](applicant-guide.md#declining-optional-items)).

1. On the **Resources** tab, expand the offering.
2. Click the edit button beside **Optional to accept**, switch it on and **Confirm**.

![Making an offering optional to accept](../img/call-offering-optional-to-accept.png)

The setting can be changed in any state of the offering. Once an applicant has declined an
item on an offering, the offering stays optional: switching it off is refused.

A declined item is not provisioned, cannot be ordered by hand afterwards, and no longer
counts against the call's budgets. The applicant's answer shows on each awarded item,
and the call's proposal export gains a **Declined by applicant** column when the call
has an optional offering. Declining the whole award still cancels the proposal, as
before.

## Role mapping

When a proposal is awarded, everyone on its team is added to the project with the project
role that their proposal role is mapped to. A new call starts with these mappings:

| Proposal role | Project role |
|---|---|
| **Proposal manager** | **Project manager** |
| **Proposal administrator** | **Project administrator** |
| **Proposal member** | **Project member** |

What each proposal role may do is described in the
[Applicant guide](applicant-guide.md#project-team). These are the default names; staff can
change them under **Administration → Roles → Adjust names**.

Change the mappings of a call under **Allocation → Role mapping**:

- **Edit** a mapping to choose another project role, or clear the project role: holders of
  that proposal role are then not added to the project
- **Delete** a mapping for the same effect, and **Add** it again later
- Mappings are not required — activation only warns with **No role mappings** — but without them projects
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

On a call that requires signed expert contracts, a panel member or reviewer without one is
still added, marked **Waiting for contract**, and gets access once both parties have signed.
See [Expert contracts and pre-assigned experts](expert-contracts.md).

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
