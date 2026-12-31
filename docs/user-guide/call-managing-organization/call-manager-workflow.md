---
requires:
  - feature:marketplace.show_call_management_functionality
  - "!feature:marketplace.call_only"
---

# Running the evaluation

**Performed by:** Call manager, and whoever acts on the current step

This page follows a submitted proposal through the call's evaluation workflow from the call
team's side: finding it, answering a step's checklist, assigning evaluators, reading
contributions and inputs, releasing reports, and completing or rejecting each step. How the
workflow itself is configured is described in [Workflow configuration](workflow-configuration.md).

!!! note
    The screenshots on this page use the *EuroHPC Regular Access* call of the
    `call_management` demo preset. Your calls will show
    different names, offerings and reviewers, and which steps you see depends on
    how the call is configured.

## Driving proposals through the workflow

### The proposals list

The **Proposals** tab (under either call management or the call's Manage view)
lists every proposal for the call with its **Name**, **Applicant**, current
**Step** and the step's responsible role, **Panel** (on calls that route
proposals to panels), **Created** date, **State** and, when the call has a
compliance checklist, **Compliance**. Click a proposal to open it. A decision held for the round's publication shows its
tentative outcome in place of the state (see [Held decisions](allocation-decision.md#held-decisions)).

![Proposals list with two rows selected for a bulk action](../img/cm-proposals-list.png)

### Act on several proposals at once

Select proposals to act on several at once from **All actions**: **Decide a
step**, **Assign a reviewer**, **Message applicants or reviewers**, **Export the
proposals (CSV)** and **Export their reviews (CSV)**.

Call managers, call organisers and staff see the selection and **All actions**;
**Assign a reviewer** also needs the right to manage the call's reviews. On an
archived call only **Message applicants or reviewers** and the exports are offered.

#### Decide a step for several proposals

**Decide a step** records one outcome, with a reason, on every selected
proposal standing at the chosen decision step. Waldur decides each proposal
as if it were completed from its own page, so the same permissions and step
gates apply. Each proposal is decided on its own: one refusal does not undo
the others. The allocation decision, assessments and steps run once per round
are decided on each proposal.

1. Choose the step (when the selection stands on more than one), the
   **Outcome** and a **Reason**, then click **Preview**.
2. The preview decides nothing yet. It shows how many proposals
   **Will be decided**, and lists each one that **Will be refused** with the
   reason: the proposal has moved on, you are on its applicant team, a
   checklist or the minimum number of reviews is not complete, and so on.
   Proposals not standing on the step are counted as
   **Not at this step, so left alone**.
3. Click **Decide** to confirm. The result lists the proposals **Decided** and
   those **Refused**, with the reason.

The call's managers and organisers decide a step in bulk, as does the step's
own completer on the call (its panel chair, say). The dialog offers only the
proposals you may act on; a refused proposal you may not act on is listed by
its id alone. A selection of up to 2000 proposals is taken at once.

A selection of more than 25 proposals is checked, and then decided, in the
background: the dialog shows how far it has got, and you can close it
meanwhile. A run that is interrupted, for example by a restart, goes on by
itself from the first proposal it had not yet decided.
**Bulk decisions**, above the proposals list, lists the call's runs
(who started each one, the step and outcome, how many proposals were decided
and refused, and whether the run is still going). Open a run to read its
result again. Each run is also recorded once in the call's event log.

#### Assign a reviewer to several proposals

**Assign a reviewer** opens the **Manual assignment** dialog with the
selected proposals filled in. Proposals that are not at a review step are
left out, and the dialog says how many. Choose the **Reviewer** and click
**Create assignment**: the proposals go into the reviewer's draft batch,
which you send from **Reviewer pool → Assignment batches** (see
[Creating a manual assignment batch](reviewer-management.md#creating-a-manual-assignment-batch)).

#### Message the applicants or reviewers of several proposals

**Message applicants or reviewers** sends your own e-mail about the selected
proposals. Under **Send to**, choose **The applicant** (the proposal's
author, or its managers once the author has left the team), **The whole
proposal team** or **The reviewers** (everyone whose review of the proposal is
in progress or submitted), then enter a **Subject** and a **Message** and click
**Send**. Each recipient gets one e-mail per proposal, linking to it, and
each proposal's activity records that you sent it, with the subject; the
applicant team reads that record too.

A message to the reviewers goes to each of them separately, names no other
reviewer and links to the recipient's own review. The applicants do not see it:
the record that you sent it is for the call team alone.

A proposal nobody on it receives mail for is skipped. The dialog then stays open
and lists the skipped proposals with the reasons. The action is
refused while the `proposal.proposal_manager_message` notification is
switched off.

#### Export the selected proposals

**Export the proposals (CSV)** and **Export their reviews (CSV)** download
the full report of the selected proposals, or of their reviews (see
[Data export](data-export.md)).

### Opening a proposal

A proposal opens on the **Call manager** view. The **workflow stepper** at the
top shows each step with its status and outcome. The sidebar on the right starts
with the **Current step** panel, which names the active step, says why it cannot
move on yet or that all contributions are in, and offers the step's actions —
**Complete step**, **Reject at step**, **Request changes**, **Advance workflow**,
**Reopen decision** and **Cancel request for changes**, as they apply. Below it
come **On this page**, listing the proposal's sections, the cost summary, and
**Assign reviewer**.

![Proposal workflow view](../img/cm-proposal-workflow.png)

![The Current step panel](../img/cm-current-step-panel.png)

The stepper makes the proposal's position obvious at a glance: completed steps
carry their outcome (for example *Eligible*, *Accepted*, *Approved*), the active
step is marked *In progress*, and downstream steps are *Pending*.

### Changing a proposal's team

Once a proposal is submitted its team is fixed for the applicant (see
[Project team](applicant-guide.md#project-team)). Call managers of the call, call
organisers of its managing organisation and staff can still change it, from the draft
until the award is accepted:

1. On the proposal's **Call manager** view, expand **Project team**. If the page says it is
   read-only, as it does for staff, click **Unlock team changes** first.
2. Use **Add → Member** or **Add → Invite by mail** to add someone, or a row's action to remove them.
   The **Invitations** tab lists open invitations, to resend or cancel.

After submission Waldur asks you to confirm, as you are changing the team for the applicant.

- An invitation the applicant sent on the draft cannot be accepted after submission.
  Resend it, and it can be accepted on your authority.
- The applicant cannot edit, cancel or delete an invitation you sent while the team is
  fixed for them.
- The rules for applicants hold for you too: a proposal keeps at least one proposal
  manager, and nobody changes their own role. If you are on the proposal's team yourself,
  you act as an applicant there, not as a call manager.
- Once the award is accepted nobody changes the proposal's team, staff included. Manage
  people on the awarded project instead.

Every change is recorded in the proposal's **Activity** section, on the **Team** tab. One
made after submission is marked *(after submission)*.

### Answering a step checklist

When the active step has a checklist and you are its responsible role, the
checklist appears as a section on the proposal. Answer the questions and click
**Submit answers**. Once every required question is answered, the section shows
an **OK** completion badge.

![Step checklist with completion badge](../img/cm-step-checklist-answered.png)

Whether the checklist blocks completion depends on its **Checklist required** toggle (see
[Evaluation checklists](workflow-configuration.md#evaluation-checklists)).

### Assigning evaluators

On a call with [evaluator roles](workflow-configuration.md#evaluator-roles), the proposal's
**Evaluators** section shows one part per role, with how many of the required holders are
assigned. **Assign *role*** searches the people eligible for the role by name, e-mail or
username. Members of the applicant team are never offered; people who already hold a role
on the proposal or have a recorded conflict of interest with it are shown but
cannot be assigned.
Each holder's row offers **Mark as lead** and **Revoke**.

![Evaluators of a proposal](../img/cm-proposal-evaluators.png)

The completer of an assignment step assigns holders while the step runs, and
the step can be completed once every role it assigns has its required holders
and its lead. Call managers can assign and revoke holders and move the lead at
any time. Assigned holders are told by e-mail; when the step asks for
conflict-of-interest confirmation, a holder reaches the proposal only after
confirming from the **Evaluator roles** tab of their reviews page.

### Contributions and the technical assessment per partition

On an assessment step with contributors, the **contributions** section of the
proposal lists one card per contribution with its status, outcome, conditions
and comment. Contributors fill in the step's form and **Submit contribution**
from their own card, using **Fill in form** and **Close form** to open and
close the step's form (a contribution without a form is its outcome and
comment); call managers and the step's completer read them all.

On a step whose contributions **can be handed to** someone (see
[Contributors](workflow-configuration.md#contributors)), the holder of a
contribution, or a call manager, uses **Hand on** to pass it to someone else,
who can **Accept** or **Decline** it; **Take back** returns it to its holder.
Call managers can reopen a submitted contribution with **Request changes** and a
message to its contributor; its answers are kept, and the applicant is not told.

On a step whose report the other evaluators approve, the submitted card reads
*Awaiting approval* and lists who approved it, who is still asked and what was
said when an earlier version was returned. **Extend deadline** moves one approver's due
date. See
[Approval by the other evaluators](workflow-configuration.md#approval-by-the-other-evaluators).

When the step takes **one contribution per requested offering**, each partition
the proposal requests gets its own card, which only that offering's team can
fill in. A partition is an offering of the service provider that runs it, such
as an HPC centre, so its assessment comes from that provider's offering
managers, not from the call-managing organisation: the call requests the
partitions and runs the evaluation, and each centre assesses its own partition.
A centre's team sees its own partition's card, not the other centres'
assessments; the call managers read them all. Each team answers **Accepted**, **Conditionally accepted** (stating the
conditions) or **Rejected**, and the last answer completes the step: *Infeasible*
if any partition rejected, *Feasible* otherwise. With **On a negative outcome:
Continue to the next step**, a proposal that one partition rejected still moves
on, and the allocation decision shows each partition's outcome and conditions.

![Technical assessment per partition](../img/cm-step-contributions-per-offering.png)

### Several assessments of one offering

A step can let an offering's team submit more than one assessment (see
[Additional assessments](workflow-configuration.md#additional-assessments)).

**Adding one.** While the step is active and before its deadline, a member of
the offering's team chooses **Add your own assessment** in the menu of the
offering's row. It gets a row of its own, marked **Additional assessment**, and
only its author can fill it in and submit it. The author can remove it with
**Take back your assessment** until it is submitted, and add it again later with
the answers kept.

![Adding an own assessment from the menu of the offering's row](../img/provider-add-own-assessment.png)

**Picking one.** A single submitted assessment stands by itself, whether it is
the team's or an additional one. When several are submitted, the step cannot be
completed until one is picked. Whoever completes the step does this with
**Pick this assessment** in the row's menu: a call manager for any offering, an
offering manager only for their own.

![Several assessments of an offering, with the menu to pick one](../img/cm-pick-assessment.png)

The outcome, conditions and recommended amounts of the picked assessment become
the offering's. The others stay on record, marked **Not picked**, and the row's
details say who picked and when. If nothing else is missing, the step may
complete at once.

![A picked and a not picked assessment of the same offering](../img/cm-picked-assessment.png)

Good to know:

- An additional assessment that was never submitted does not hold the step. If
  the rest of the work is done first, the step completes without it.
- One sent back with **Request changes** does hold the step until it is
  submitted again or taken back.
- While the step is active, submitting another assessment of the offering, or
  sending the picked one back, undoes the pick, and one has to be picked again.
- A proposal can still be declined at the step without a pick.
- An author found to have a conflict of interest has their additional
  assessment withdrawn while the step is active. If it was the only one
  submitted for the offering, the team's own assessment opens again.

### Completing a step without all it asks for

A step normally completes only with its minimum of reviews or contributions,
and with every approval of its report. When one of them will not come, a call
manager can still complete it: **Complete step** then says what is missing,
such as *2 of 3 required reviews submitted*, and asks **Why you complete it
anyway**.

![Completing a step short of an approval](../img/cm-complete-step-override.png)

- At least one contribution must be submitted.
- Reviews still being written are closed, and their reviewers are told.
- What was missing and the reason are recorded in the proposal's activity and
  shown with the step on the progress tracker, to the call team only.
- Required questions, unassessed offerings and a **Minimum score threshold**
  still apply.

### Reviewer suggestions

On a step that **collects reviewer suggestions**, each holder of the step's
evaluator role — each rapporteur — can **Suggest a reviewer** from their own
**Suggested reviewers** section: an existing user, or an e-mail address for someone without an account,
with a **Note** on their expertise. A rapporteur can take a suggestion back
while it is pending.

Call managers read them in the proposal's **Reviewers suggested by the
evaluators** section, merged per person with who suggested them and their notes, and flagged when the
person has a known conflict of interest, holds an evaluator role, is on the
applicant team or is already in the pool. From there:

- **Invite to pool** sends the call's ordinary reviewer-pool invitation, with
  its response window. Someone already in the pool is linked instead of
  invited again, an expired invitation is sent again, and someone who declined
  is not re-invited — the result says so.
- **Discard** drops a suggestion.
- **Assign to review** appears once a suggested reviewer has accepted, and
  assigns them through the usual manual assignment.

A suggestion's status — *Suggested*, *Invited*, *Accepted*, *Declined*,
*Invitation expired* or *Discarded* — follows the pool invitation. The
applicant team never sees suggestions.

![Suggested reviewers on a proposal](../img/cm-suggested-reviewers.png)

### Input steps and the response to reviews

A step with **input steps** shows a ***step*: inputs** section on the proposal
with what those earlier steps produced: their submitted contributions and
answers, and their reviews. Those overseeing the call always read it; the
step's contributors and completer read it once the step has started.

A **response to reviews** is an applicant step whose inputs are the reviews and
questions the applicant should answer. The applicant reads them without the
reviewers' names or private comments, fills in the step's form and submits the
response. If the applicant does not answer before the deadline, the step ends as
*No response* and the workflow moves on. Who reads which inputs, and which steps
are safe to show the applicant, is described under
[Input steps](workflow-configuration.md#input-steps).

### Releasing the consolidated report

When an assessment step is set to **Release the report to the applicant**, the
proposal's **Feedback to the applicant** section shows it to the call team as
*Not released* once the step is completed. **Release to applicant** opens a
dialog where you can leave the report as it is or enter an **Edited text** that
the applicant reads instead. A report is released once; the section then shows
when and by whom.

![Releasing a report to the applicant](../img/cm-release-report.png)

The step's completer — the rapporteurs on the Extreme Scale template — or a call
manager can release it. The applicant reads released reports even on calls that
keep reviews hidden, but not while the allocation decision is held for the
round's publication. Completing the step notifies the call managers when the
call has that rule, as the template does.

### Completing or rejecting a step

On the proposal page, a user who may complete the active step can:

- **Complete step** — opens a dialog asking for an **Outcome** (required) and an optional **Comment**. When the step advances immediately, this also moves the proposal to the next enabled step.
- **Reject at step** — asks for a **Rejection reason** (required) and ends the workflow.
- **Advance workflow** — shown only when the step is held for manual advance and is waiting to be advanced.
- **Reopen decision** — takes back a decision held for the round's publication; see [Held decisions](allocation-decision.md#held-decisions).

Choose an outcome from the step's allow-list (for the administrative check, *Eligible* or
*Ineligible*) and add an optional comment. The dialog may also show:

- that the step is waiting for a lead, or **cannot move on yet** because work is missing — tick **Complete it without that work** to let your outcome stand in for it;
- **Completing now leaves a later step short**, for example of reviewers — tick **Complete the step anyway** to go ahead;
- the score gate: while the average score is below the step's threshold, only the declining outcome can be chosen;
- on the allocation decision, the **Call budget** table; when the award exceeds what remains, **Override the budget** with a reason (on a call that enforces its budget strictly, only staff may);
- on an applicant step answered by staff, **You answer for the applicant** and a required reason, which the applicant is told along with who answered.

![Complete step dialog](../img/cm-complete-step-dialog.png)

If the step's checklist is **required** and any required question is still
unanswered, **Complete step** is disabled and explains why on hover — *Answer the
required checklist questions before completing this step*. Answer the checklist
first, then complete the step. On a step with contributors, the hover text says
instead that the required questions are answered on the step's contributions, by
those who contribute to it.

![Checklist gate blocking completion](../img/cm-checklist-gate-blocked.png)

!!! warning
    The required-checklist gate is enforced by the backend, not just the UI: a
    step with a required checklist cannot be completed — via any client — until
    all required questions are answered. Advisory checklists never block.

    The same applies to the **Minimum contributions**, **Minimum reviewers** and
    **Minimum score threshold** gates, which count only the step's *submitted*
    contributions — on a review step, its submitted reviews.

    One exception cuts across all three: a **Declined** outcome is never blocked,
    so a weak proposal can always be turned down regardless of how much of the
    evaluation was completed.

To send a proposal back or knock it out at the current step, use **Reject at
step** instead and record the reason. To have the applicant fix part of the proposal while it
stays at the step, use a [request for changes](requests-for-changes.md).

What an outcome does next — continue, reject or cancel, and what happens when the last step
completes — is described under [Step completion](workflow-configuration.md#step-completion).

### Choosing the evaluation track

On a call with [evaluation tracks](workflow-configuration.md#evaluation-tracks), **Complete step** on the check that sorts the proposals also asks for the **Evaluation track**. The call's default is preselected. **Decide a step** for several proposals puts all of them on the track you pick, or each on its default.

![Completing the administrative check with a track](../img/cm-choose-track.png)

The proposals list has an **Evaluation track** column and filter. The proposal's **Project details** show its track, with a pencil to change it. **Change evaluation track** in the row menu of the proposals list does the same, and is greyed out with the reason when the track can no longer change:

- The change needs a reason, which is recorded on the proposal for the call team.
- It is possible until the proposal has passed the steps right after the check.
- Steps the new track leaves out are skipped, and reviews still being written on them are closed. Steps it adds start.
- It is refused once an evaluation that would be dropped has been submitted.

![Changing the evaluation track](../img/cm-change-track.png)

### Confirming a resubmission

On a call that [accepts resubmissions](workflow-configuration.md#resubmissions), an applicant may name the earlier proposal. The proposal's **Project details** show it under **Resubmission of**, marked **Not confirmed yet**. Open it with the pencil:

- **Confirm the resubmission** lets the evaluators read the earlier report. When you complete the check, the track for resubmissions is then preselected. If the earlier proposal was turned down before its report was written, there is nothing to start from and the default track stays preselected.
- **Not a resubmission** removes the link. The applicant cannot name an earlier proposal again. A proposal on the track for resubmissions has to be [moved to another track](#choosing-the-evaluation-track) first, so that it gets the evaluation it skipped. Answers an expert already saved from the earlier report stay.

A reason is optional, and only the call team reads it. After you confirm it, the same pencil opens **Remove the resubmission link**, until a report that starts from the earlier one is submitted. Nobody reads the earlier evaluation through the link before you confirm it.

![Reviewing a resubmission](../img/cm-review-resubmission.png)

## Topics on other pages

This page used to cover the whole call manager journey. Those parts now live with their topic:

### The evaluation workflow

Step kinds, outcomes and the rules across a call's steps: see
[Workflow configuration](workflow-configuration.md).

### Landing in call management

The organisation's **Call management** dashboard: see
[Dashboards and reports](dashboards-and-reports.md#call-management-dashboard). The calls list:
see [Creating and configuring a call](creating-a-call.md#finding-your-calls).

### Setting up a call

General settings and configuration: see [Creating and configuring a call](creating-a-call.md).
The workflow steps: see [Configuring workflow steps](workflow-configuration.md#configuring-workflow-steps).

### Configuring a workflow step

See [The step dialog](workflow-configuration.md#the-step-dialog) and
[Per-step settings](workflow-configuration.md#per-step-settings).

### Required vs advisory checklists

See [Evaluation checklists](workflow-configuration.md#evaluation-checklists).

### Evaluator roles

Defining the roles: see [Evaluator roles](workflow-configuration.md#evaluator-roles). Assigning
holders on a proposal: see [Assigning evaluators](#assigning-evaluators) above.

### Building the reviewer pool

See [Reviewer management](reviewer-management.md#reviewer-pool-management).

### Conflict of interest

See [Conflict of interest management](coi-management.md).

### Completing a step for the whole round

See [Round steps and rankings](round-rankings.md#completing-a-step-for-the-whole-round).

### Ranking and meeting notes

See [Round steps and rankings](round-rankings.md#ranking-and-meeting-notes).

### The allocation decision

See [Allocation decision and award](allocation-decision.md#the-allocation-decision).

### Awarded resources

See [Allocation decision and award](allocation-decision.md#awarded-resources).

### Held decisions

See [Allocation decision and award](allocation-decision.md#held-decisions).
