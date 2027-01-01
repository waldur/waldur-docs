---
requires:
  - "!feature:marketplace.call_only"
---

# Applicant guide

This guide follows an **applicant** (a principal investigator or proposal
submitter) end to end: finding an open call, creating and filling in a proposal,
answering the call's compliance checklist, submitting, tracking the proposal
through the evaluation workflow, reading technical-assessment feedback when the
call shares it, responding to the reviews and reading released reports on calls
that use them, and finally responding to an award.

For the call manager's side of the same workflow see
[Running the evaluation](call-manager-workflow.md); for the reviewer's side see
[Reviewing proposals](reviewer-workflow.md). What calls and proposals are is
summarised in the [overview](overview.md).

!!! note
    Screenshots in this guide use the *2025 Spring HPC Allocation Call* demo
    call, which shares its technical assessment with applicants and includes an
    award-response step; those of the response to reviews and the released
    report use a call created from the
    [Extreme Scale template](extreme-scale-template.md). Your calls will show
    different names, offerings, checklists and reviewers, and the steps you see
    depend on how the call manager configured the call.

!!! tip "Service access modes"
    How applicants reach calls depends on the deployment's service access mode. In a marketplace-only
    deployment they apply from an offering and see *access requests* instead of proposals — see
    [How you reach services](../end-users/service-access-modes.md).

## Using the Applicant workspace

The **Applicant workspace** is a separate app that holds only what an applicant
needs. Open it from the quick shortcuts menu. If it is not there, it has not been
enabled for you: staff decide who is offered it (see
[Offering a micro-app to selected users](../staff-users/feature-rollout.md#offering-a-micro-app-to-selected-users)).

It works on the same proposals as the portal. You can start a draft in one and
finish it in the other, and everything this guide says about the form applies to
both.

- **My proposals** lists what waits for you, your drafts and your submitted
  proposals.
- **Open calls** lists the calls with a round open now or later. **Apply to
  call** starts a proposal and opens it in the app.

![My proposals in the Applicant workspace](../img/applicant-workspace-my-proposals.png)

Open a draft to fill in its project details, application form, resource requests
and team, then click **Submit**. When the evaluators
[request changes](#when-changes-are-requested), you make and submit them there
too. Once submitted, the proposal is read-only and shows where it is in the
evaluation.

![A draft proposal in the Applicant workspace](../img/applicant-workspace-proposal.png)

### How your work is saved

The app saves a draft by itself, a couple of seconds after you stop typing. The
line under **Save as draft** tells you whether everything is saved:

- **Saved**: you can close the page.
- **Not saved. Trying again…**: the connection or the server failed. The app keeps
  trying; leave the page open.
- **Saved, except the fields marked as invalid.**: correct those fields, and they
  are saved too.
- **Saved, except what is not filled in completely.**: for example, a science field
  without its share.

What you typed but the app has not saved yet is kept in the browser tab and comes
back when you reload the page. Files are not.

When someone on your team changes the same field while you edit it, nothing is
replaced. The app shows both versions at the top of the form: click **Keep mine**
or **Use the saved one**. Everything else you changed is saved meanwhile. You can
submit once you have picked.

![Two versions of the same field to choose from](../img/applicant-workspace-two-versions.png)

Two cases are saved only when you click the button:

- changes made after the evaluators asked for them, with **Save changes**
- drafts edited in the portal, with **Save as draft**. The portal does not check
  whether someone else changed a field meanwhile, so agree who edits there.

Some things are done only in the portal, and the app links to them:

- [responding to the reviews](#responding-to-the-reviews), reading released
  reports and [responding to an award](#responding-to-an-award)
- withdrawing a proposal
- reading reviewers' comments on a single field
- requesting a resource whose options the app cannot show; the request dialog
  then links to the portal

The app opens only proposals whose team you are on.

## Finding an open call

Open **Calls → Calls for proposals** from the sidebar. Once you have proposals, the
page opens with summary cards of your own work — **In draft**, **In review**,
**Awarded** and the **Next draft deadline** — each linking to the matching proposals.
Below them, three tabs list the **Open calls** you can apply to, **All calls**, and the
**Available offerings** the calls grant access to. Each call card shows the managing
organisation, a short description and the submission **cutoff**.

![Calls for proposals dashboard with open calls](../img/applicant-open-calls.png)

Use **Details** to read a call's full description and eligibility rules, or the
**All calls** tab to browse the complete catalogue.
When you have found the call you want, click **Apply to call**.

![Public calls listing with active calls](../img/scenario_public_calls.png)

The call's details page offers the same with **Apply to round**.

![Call detail with application button](../img/scenario_call_detail.png)

!!! tip
    The **Calls for proposals** catalogue is also reachable without signing in,
    from the public landing page — handy for sharing a call with colleagues.

A call marked *This call restricts who may apply* checks who you are before you
can apply; when you do not qualify, **Apply to call** is disabled and the call's
page says *You are not eligible to apply to this call.*

### How many proposals you may have at once

A call-managing organization may limit how many proposals one applicant holds
with it at a time, across all of its calls. A proposal you created counts while
it is **Submitted** or **In review**, and once **Accepted** for as long as its
project runs. Drafts, rejected and cancelled proposals do not count, nor do
proposals on which you are only a team member.

At the limit you cannot start or submit another proposal to that
organization's calls. The call's page says *You have reached your proposal
limit.*, **Apply to call** is disabled, and both tell you *You have reached the
maximum of N active projects or pending proposals*; submitting a draft is
refused with the same message. You can apply again once one of them is decided
against, withdrawn, or its project has ended. A draft you have already started
stays a draft; submit it when a place frees up.

If you also fail one of the call's other restrictions, the page shows the
general *You are not eligible to apply to this call.* instead.

## Starting a proposal

**Apply** opens the **Create proposal** dialog. It confirms the call name, the
round you are applying to and the round deadline. Give your proposal a **Name**
and click **Create**.

![Create proposal dialog](../img/applicant-create-proposal-dialog.png)

The proposal opens in the **Applicant** editor. The **Progress** panel on the
right tracks each section's completion and holds the **Submit** and **Save as
draft** actions; the main area presents the sections as expandable cards. A
proposal stays in **Draft** — and is never seen by the call team — until you
submit it, so you can save and return as often as you like.

The editor opens on **Details overview**, a read-only summary of the call, round
and deadline you are applying under. The editable sections follow.

### Project details

Expand **Project details** and describe your project:

| Field | Notes |
|---|---|
| **Name** | Required |
| **Summary** | Required |
| **Description** | Optional, longer free text |
| **Science fields** | Optional unless the call requires them; up to 20 research fields, each a sub-domain from the taxonomy your deployment maintains with its share in percent. A draft may be saved with shares short of 100%; to submit, they must total exactly 100%. The field with the largest share (the first listed on a tie) is marked **Primary**: it decides which panel evaluates the proposal |
| **Project duration** | A choice from the lengths the call offers, when it offers any. Otherwise read-only: the longest subscription you request under **Resource requests**, or the duration the call fixes; see below |
| **Upload supporting documentation** | Optional, unless the call requires documents; the form says how many are missing |
| **Contact emails** | Only if the call asks: comma-separated addresses that get a copy of every mail sent to you about the proposal |

Required fields are marked with a red asterisk, and the card header shows how
many fields are filled. **Project details** is expanded when the page opens, so
this is the first section you see.

Which of these fields you see, and which you must fill in, is set per call.
**Name** is always required; each of the others may be required, optional, or
not shown at all. A call can also use its own names for the fields. See
[Project details fields](application-form.md#project-details-fields) for the
call manager's side of it.

![Project details step](../img/applicant-project-details.png)

Under **Science fields**, add a row for each research field of the project:
pick its sub-domain and type its share in whole percent. **Add science field**
fills in the share still missing, the total under the rows stays red until the
shares make 100%, and the **Primary** badge follows the largest share. A row
left without a sub-domain or a share is not saved. The field is shown only
where staff have enabled science domains (see
[Science domain management](../staff-users/science-domain-management.md)).

![Science fields with three sub-domains, their shares and the primary field](../img/applicant-science-fields.png)

!!! note "Project duration"
    When the call offers a list of lengths, choose one under **Project
    duration**; no subscription you request may run longer, and the award may
    move the project to another length from the list. Otherwise you are not
    asked how long the project should run. When the call sets a
    fixed duration, the project lasts exactly that long, and any subscription
    length you choose must fit inside it. Otherwise, when a resource you
    request is sold by the month, you choose the subscription length on that
    request, and the project lasts as long as the longest subscription. When
    the call sets no fixed duration and nothing you request is sold by the
    month, the project has no end date. The **Project details** card and the
    **Summary** panel state the length this comes to.

### Resubmitting an earlier proposal

Some calls also ask whether you are resubmitting. In **Project details**, under
**Resubmission of an earlier proposal**, pick the earlier proposal. The list holds proposals you can
edit that were not awarded and whose result has been released, from this call and
from the earlier calls it accepts. You can change or clear the choice until you
submit. The call team then confirms it, and the evaluators read the report on the
earlier proposal while they write the new one.

![Naming the earlier proposal](../img/applicant-resubmission.png)

### Resource requests

Expand **Resource requests** to choose what you need. On a **template-based**
call you request resources only through the call manager's resource
templates; each fixes its offering, plan, amounts and attributes. Depending on
the call:

- **Several templates** — tick the ones your project requires (here, the
  *GPU Compute Package*) and click **Save**.
- **One template** — choose one with its radio button and click **Save**.
  Choosing another replaces it. The proposal cannot be submitted without one.

![Resource requests step](../img/applicant-resource-requests.png)

A proposal started from an offering page already requests that offering's
template, unless several templates use it; then choose one here.

!!! note "Offerings you can request once"
    A call can allow one request per proposal for an offering. Once requested, it
    shows as *(already requested)* in the **New resource** dialog and cannot be
    chosen again: edit or remove the existing request instead. Of several
    templates that use such an offering, keep one; **Save** stays disabled until
    you do.

!!! note "Requests that are not from a template"
    A request whose template was deleted, or that was not made from one, is
    flagged above the templates. Choose a template and click **Save** to
    replace it; until then the proposal cannot be submitted.

!!! note "Purchase orders"
    When an offering requires a purchase order, supply its reference or
    document on the resource request. The request can be saved without one,
    but the proposal cannot be submitted until it is there — see
    [Purchase orders in calls](purchase-orders.md).

#### Questions on a resource request

An offering of the call may ask its own questions on each request for it, such
as the partition, node hours or wall-clock time you need. They are answered on
the request, and each request keeps its own answers:

- **When you add a resource** with **Add resource**, the **New resource**
  dialog ends with a **Details** page holding the offering's questions, after
  **Select offering**, **Configure request** and, where the offering has one,
  **Additional configuration**. They work as the compliance checklist's
  questions do, including follow-up questions and tables of rows. **Create**
  stays disabled until the required questions shown are answered, and saves
  the request together with its answers. **Edit resource request** reopens the
  dialog with the saved answers. If the request is saved but an answer is
  refused, the dialog stays on **Details** with the message under the question;
  correct it and save again, which updates the same request rather than
  creating another one.
- **On a template-based call**, the templates table has a **Request details**
  column. Once the template is saved, **Answer questions** in its row opens the
  questions of that request.

A request with a required question still unanswered says *Questions to answer:
edit the request* in the table, the **Resource requests** step is not ticked,
and **Submit** stays disabled. The submission is refused with a message naming
the offering and the questions, such as *Answer the required questions of the
resource requests: GPU Partition (Node hours).*

Expand a request in the table to read its answers under **Request details**.

### Compliance checklist

When the call has a **compliance checklist**, a **Compliance checklist** step
appears between project details and resource requests. Answer every required
question; the card header tracks your progress as *n/N answered*, and its
subtitle warns that *additional questions may appear based on your answers* — so
the total can grow as you answer. A form divided into sections shows several
cards instead, see [Forms divided into sections](#forms-divided-into-sections).

![Compliance checklist with a follow-up question shown based on an earlier answer](../img/applicant-compliance-checklist.png)

Checklists support many question types — single- and multi-select, numbers,
dates, file uploads, confirmations and more (see
[Checklists and forms](checklists-and-forms.md)). Some questions are
**conditional**: answering one may reveal a follow-up, flagged with a
*Shown based on: …* hint naming the answer that triggered it.

A question may also hold your answer to limits, which the form states next to
it:

- **How many options or files**: such as *Choose 1 to 2 options* or *Upload
  at least 2 files*. A question below its minimum still counts as unanswered,
  though you can save the draft.
- **Pages of a PDF**: an upload hint such as *PDF, max. 3 pages*. A longer
  file is refused when you save, with a message naming it.
- **Rules across the rows of a table**: a column may have a total, such as
  shares adding up to 100%, shown under the rows as you type, or answers that
  may not repeat from row to row. A row that repeats an answer is flagged in
  its cell.

Web links in a question's guidance open in a new tab, so your unsaved answers
stay in the form.

#### Forms divided into sections

When the call has divided its form into **sections**, there is no **Compliance
checklist** step. Each section is its own card between project details and
resource requests, with its own entry in **Progress** and a count of its own
questions:

![Each section of the call's form as its own card, with its own entry in Progress](../img/applicant-form-sections.png)

- A section may appear or disappear as you answer. Here, *Earlier submissions*
  appeared when the last question of *Your proposal* was answered *Yes*. Answers
  you gave in a section that disappears are kept and come back with it.
- A section marked **Optional** has nothing you must answer, so you can leave it
  empty. An answer you do give must still be valid before you can submit.
- Questions outside any section have a card too, named after the title above them
  or the form itself.
- Cards that only hold text, such as instructions, are not listed in **Progress**.

### Project team

Expand **Project team** to add the colleagues who work on the proposal with you.
Creating a proposal makes you its **Proposal manager**. Each person on the team has one
of three roles:

| Role | Reads the proposal | Edits the draft | Submits and withdraws it, changes the team |
|---|---|---|---|
| **Proposal manager** | Yes | Yes | Yes |
| **Proposal administrator** | Yes | Yes | No |
| **Proposal member** | Yes | No | No |

If the proposal is awarded, the team moves on to the project that is created for it,
in the project roles the call sets (see
[Role mapping](call-resources-and-team.md#role-mapping)).

While the proposal is a draft, its managers use **Add → Member** to add someone who already
has an account, or **Add → Invite by mail** to invite someone. These rules apply:

- **At least one manager.** A proposal cannot be submitted without a proposal
  manager, and its last manager cannot be removed: give someone else the role first.
- **Not your own role.** Nobody can change or remove their own role on a proposal.
  Ask another proposal manager, or a call manager.
- **No change of role in place.** To give someone another role, remove them and add
  them again with the new one.

!!! note "Role names"
    This guide uses the default role names. Staff can rename the roles under
    **Administration → Roles → Adjust names**, so yours may read differently.

#### After you submit

The team is part of what you submit, so it is fixed from then on. You can no longer add,
invite or remove anyone: ask the call manager to do it. There are two things to know:

- An invitation you sent on the draft can no longer be accepted once the proposal is
  submitted, until a call manager sends it again. Have your colleagues accept before
  you submit.
- An invitation the call manager sent is theirs: you cannot change or cancel it.

If the call team [asks you for changes](requests-for-changes.md) and includes the
project team, you can change it until you submit the changes. Once you accept an award,
the proposal's team is settled for everyone: manage people on the awarded project instead.

#### Handing a proposal over

Some calls keep **one proposal manager per proposal**. On such a call, giving
someone else the **Proposal manager** role hands the proposal over to them:

- they become the proposal's manager and applicant, and the proposal counts
  against their limit of active proposals, where the organisation has one;
- you stay on the team as a proposal administrator: you can still edit the draft,
  but no longer submit or withdraw it, or change who manages it;
- other open invitations to manage the proposal are canceled.

The dialog warns you before you add or invite the new manager. Adding them hands the
proposal over at once; an invitation does so when it is accepted. Both of you
are notified by email.

The team sees the new applicant's name, email and organisation, but not their other
personal details. The previous applicant cannot evaluate the proposal, even after
leaving its team.

After submission only the call team can hand a proposal over, unless a request for
changes opens the project team to you.

## Reviewing and submitting

Before submitting, review each section. The **Submit** button stays disabled
until every required step is complete — the **Progress** panel shows a green tick
against finished sections and an empty circle against those still needing input.

![Reviewing the proposal before submitting](../img/applicant-review-submit.png)

When everything is complete, click **Submit** and confirm. Only a proposal manager
of the team can submit; other team members see *Only the proposal manager can submit
the proposal.* instead of the button. A note beneath the button records
that submitting means agreeing to the platform's terms of service and privacy
policy. The proposal moves out of **Draft** and into the evaluation workflow, and
the call team can now see it.

!!! warning
    Submit before the round **deadline**. Once the round closes you can no longer
    submit, and a proposal left in **Draft** is not evaluated by that round. On
    most calls it is not lost either: it moves into the call's next round and
    stays editable, and you are emailed the new deadline. A draft left at the
    last round's cut-off, or on a call that has carry-over turned off, is
    cancelled — see [Drafts at the cut-off](call-rounds.md#drafts-at-the-cut-off).

!!! note "Waiting for the round cut-off"
    Some calls evaluate all proposals of a round together. On such a call your
    proposal stays **Submitted** after you submit it, and nothing happens to it
    until the round's cutoff date has passed. Evaluation then starts for every
    proposal of the round at once, and yours moves to **In review**, usually
    within an hour of the cut-off. Until then the proposal's stepper shows
    *Submitted — evaluation starts after the round cut-off.* under
    **Submission**, with no later step highlighted. Waiting as **Submitted** is
    expected, not a sign that something is wrong.

## Your proposals

Open **Calls → My proposals** to see everything you have created, across all
calls, with its call, round deadline and current **state**. Use the state filter
to focus on drafts, submitted, in-review or accepted proposals.

![My proposals list with states](../img/applicant-my-proposals.png)

Proposal states an applicant sees:

| State | Meaning |
|---|---|
| **Draft** | Not yet submitted — only you can see it |
| **Submitted** | Submitted and awaiting evaluation — on calls that evaluate at the round cut-off, until the cut-off has passed |
| **In review** | Moving through the evaluation workflow — on calls that announce results together for the whole round, until the round's results are published |
| **Accepted** | Approved — a project and resources have been (or are being) provisioned |
| **Rejected** | Not funded |
| **Canceled** | Withdrawn, or an award you declined |

### Withdrawing a proposal

To take a submitted proposal out of evaluation, a proposal manager of its team
uses **Withdraw proposal** on it and may give a reason. The confirmation warns
that *A withdrawn proposal cannot be resubmitted.* This works while the
proposal is **Submitted** or **In review**; it moves to **Canceled**, and the
call managers are told. Once an award awaits your answer, decline the award
instead. A proposal still in **Draft** is not withdrawn but deleted, with
**Delete draft**.

## Tracking progress

Open a submitted proposal to follow it through the call's **evaluation
workflow**. The **stepper** at the top shows every step, with completed steps
ticked, the current step highlighted, and later steps greyed out. Here the
proposal has cleared *Administrative check* and *Technical assessment* and is in
*Expert review*.

![Tracking a proposal through the workflow stepper](../img/applicant-tracking-status.png)

The sections below the stepper are read-only once submitted, so you always see
exactly what you sent. Editing a submitted proposal is refused, not just
hidden: your requested resources, documents and checklist answers are fixed at
the moment you submit, and only the call team can change them afterwards —
unless they ask you to (see [When changes are requested](#when-changes-are-requested)).
A draft you leave open when the round closes is not affected — it moves into
the call's next round and stays editable, because it was never submitted (see
[Drafts at the cut-off](call-rounds.md#drafts-at-the-cut-off)).

### When changes are requested

On some calls an evaluation step can send your proposal back to you for
changes instead of rejecting it. You are notified, and the proposal shows
*Changes requested at <step>* with the message, the parts you may edit and,
when set, the date to submit the changes by. The proposal stays **In review**.

Only the parts listed become editable — for example the summary, supporting
documentation or resource requests. Make the changes and click **Submit
changes** in the **Progress** panel; the step then continues with what you
changed. If the due date passes first, the request lapses and the step
continues with the proposal as it stands.

Which steps appear, and how much of each you can see,
depends on the call's configuration at the moment you submitted (see
[Workflow configuration](workflow-configuration.md#rules-across-a-calls-steps)).
Steps that were not part of your proposal's sequence are omitted from the
stepper, so two proposals in the same call can show different steps if the call
was reconfigured between their submissions.

### When you hear the decision

Some calls announce every allocation decision of a round together. On such a
call your proposal stays **In review** until the call manager publishes the
round's results, even if the decision has already been taken. The tracker shows
the decision as the current step — named *Decision* when the call keeps the step
internal — with *Your proposal is being reviewed.* beneath it. Then every
applicant of the round is notified at the same time, and the proposal moves on: to **Responding to an award**, to
**Accepted**, or to **Rejected**.

![A proposal in review while its round's results are not yet published](../img/applicant-held-decision-in-review.png)

## Technical-assessment feedback

Some steps can be made **visible to applicants** by the call manager. When the
**Technical assessment** step is shared, its **contributions** section shows the
assessment of each service provider. On a call that assesses each requested
partition separately, there is one card per partition, filled in by the team of
the provider that runs it, with its outcome —
**Accepted**, **Conditionally accepted** with the conditions, or **Rejected** —
and the provider's comment. A partition that rejected your proposal does not
necessarily end it: some calls carry on to the decision with the other
partitions.

![Technical assessment per partition visible to the applicant](../img/applicant-technical-assessment.png)

!!! note
    You only see this section when the call manager has marked the step
    **applicant-visible**. On calls that keep technical assessments internal, the
    section does not appear — this is expected, not an error. Whether you see who
    wrote an assessment depends on the call, and per-partition outcomes stay
    hidden while the call holds decisions for the round's publication.

## Responding to the reviews

Some calls ask you to respond to the reviewers before the decision. The
proposal then shows a step named by the call — *Response to reviews*, say —
with **Respond by *date*.** and, above your response form, what you are
responding to: the reviews and the evaluators' questions the call lists for
the step. Reviews appear without the reviewers' names or their private
comments.

Fill in the response form and click **Submit response**. You are asked to
confirm, as a response cannot be changed afterwards; the answers in the form
are saved with it. If an answer is refused, the response is not submitted and
the form shows what to correct. **Save answers** keeps a draft without
submitting, and leaving the page with answers not saved asks first. Any of the
proposal's managers can submit the response; the whole team reads it once it
is submitted. A response submitted with nothing in the form reads *Submitted
without a response*.

![Responding to the reviews](../img/applicant-response-to-reviews.png)

!!! warning
    The response step has a deadline. If it passes without a response, the step
    ends as *No response* and the proposal moves on to the decision without it.

## Feedback to the applicant

Calls can release a report to you, such as the panel's consolidated report.
Released reports appear in the **Feedback to the applicant** section of the
proposal, with the date they were released. What you read may be an edited
version prepared for applicants. A call that announces its decisions together
for the whole round releases nothing to you before the round's results are
published.

![A released consolidated report](../img/applicant-released-report.png)

## Responding to an award

If the call includes an **award response** step, an approved proposal pauses for
your decision before resources are provisioned. The stepper shows an *Award
response* step. The side column — **Current step** and **On this page** — shows the
decision's comment, warns *The award differs from your request* when it does, and ends
with **Accept award** and **Decline award**. Any proposal manager of the team can
answer.

![Accept and decline award controls](../img/applicant-award-response.png)

The award may differ from what you requested: the call manager can change
amounts, move an item to another offering of the call, or add and remove items.
The **Awarded resources** section on the proposal shows what was granted. An item
awarded as requested carries no badge; the others are marked **Changed**, **Moved**,
**Added** or **Not awarded**, and the **Summary of the award**
totals its estimated cost. You see this section once the decision is released
to you; it is read-only.

![Awarded resources as the applicant sees them](../img/applicant-awarded-resources.png)

**Accept award** asks you to confirm; once you do, the awarded resources are
provisioned, a project is created under the call-managing organisation and your team is
granted access.

![Accept award confirmation](../img/applicant-award-accept.png)

### Declining optional items

A call can mark some of its offerings as optional to accept, typically support or
training offered alongside the resources. Items awarded on such an offering carry an
**Optional** badge in **Awarded resources**.

![An optional item in the awarded resources](../img/applicant-awarded-optional-item.png)

**Accept award** then opens a dialog that lists the optional items, each switched on.
Switch an item off to decline it and keep the rest of the award.

![Accepting an award with an optional item](../img/applicant-award-accept-optional.png)

A declined item is not provisioned. It is marked **Declined by applicant**, and the call
managers and the offering's managers are told.

![An item the applicant declined](../img/applicant-award-declined-item.png)

Only optional items can be declined this way. To decline everything, use **Decline
award**: when every awarded item is optional, the dialog refuses to accept none of
them. Your answer to each item is final once the award is accepted.

**Decline award** asks for a **Reason for declining** — it is required — and
moves the proposal to **Canceled**. Use it when you can no longer take up the
allocation.

![Decline award requires a reason](../img/applicant-award-decline.png)

!!! tip
    Not every call uses an award response step. When it is absent, an approved
    proposal is provisioned automatically as soon as the decision is released
    to you, without asking you to confirm. On a call that allocates on a fixed
    date, the project starts on the round's allocation date.

### After acceptance

An accepted proposal gains an **Allocation outcome** section: the project it produced
and, for each requested and awarded item, the resource that came of it. On a call with
steps after the award, an **Extensions and final report** section lets the team
**Request extension** of the project, and holds the final report once the call team opens
it towards the project's end (see
[After the award](allocation-decision.md#after-the-award-extensions-and-final-reports)).

![The Allocation outcome of an accepted proposal](../img/applicant-allocation-outcome.png)

## Related guides

- [Calls for proposals overview](overview.md) — calls, roles and lifecycles
- [Checklists and forms](checklists-and-forms.md) — question types and conditional visibility
- [Running the evaluation](call-manager-workflow.md) — how call managers drive proposals through the workflow
- [Reviewing proposals](reviewer-workflow.md) — the reviewer's perspective
- [Purchase orders in calls](purchase-orders.md) — supplying a purchase order with a resource request
