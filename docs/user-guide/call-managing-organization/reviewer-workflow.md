---
requires:
  - "!feature:marketplace.call_only"
---

# Reviewing proposals

This guide follows a **reviewer** through the review itself: declaring conflicts of interest,
finding assigned proposals, evaluating a proposal, and submitting a scored review — including
the required **conflict-of-interest (COI) confirmation** that some calls enforce before a
review can be submitted — and, on calls that use them, working as a rapporteur.

For the reviewer profile, pool invitations and the reviews page see
[Reviewer profile and invitations](reviewer-guide.md); for the call manager's side of the same
workflow see [Running the evaluation](call-manager-workflow.md).

!!! note
    Screenshots in this guide use the *2025 Spring HPC Allocation Call* demo
    call, whose **Expert review** step has both blind review and COI
    confirmation enabled. Your calls will show different names, proposals and
    reviewers, and the COI confirmation appears only when the call manager has
    enabled it for the review step.

## Before you start

To review proposals you need:

1. A **published** reviewer profile — see
   [Getting started as a reviewer](reviewer-guide.md#getting-started-as-a-reviewer).
2. An **accepted** invitation to the call's reviewer pool — see
   [Accepting a pool invitation](reviewer-guide.md#accepting-a-pool-invitation).
3. At least one proposal **assigned** to you by the call manager, accepted on your
   [Assignments](reviewer-guide.md#assignments) tab.

## Accepting a reviewer invitation

See [Accepting a pool invitation](reviewer-guide.md#accepting-a-pool-invitation).

## Declaring a conflict of interest

Conflicts of interest are handled in two complementary ways:

- **Automatically** — the call manager's COI tooling cross-references your
  profile (affiliations and publications) against each proposal's team. Keeping
  your profile up to date makes this detection accurate.
- **By you** — on a call that asks reviewers to confirm having no conflict,
  choose **Accept** on the assignment and then **Report a conflict**: it is
  recorded for the call managers, and the assignment is blocked until they
  settle it. On other calls, decline the assignment and give the conflict as
  the reason. A conflict that comes to light after you have accepted, raise
  directly with the call manager.

Detected conflicts are triaged by the call manager, who may dismiss, waive with
a management plan, or recuse you from the proposal. The conflict types,
severities and handling rules are described in
[COI management](coi-management.md).

### Confirming no conflict of interest when accepting

When a step of the call has **Conflict of interest confirmation** enabled (see
[Per-step settings](workflow-configuration.md#per-step-settings)), you confirm
having no conflict of interest when you accept the assignment, before the full
proposal opens to you:

1. On **My reviews → Assignments**, or on **Tasks** in the Expert workspace,
   choose **Accept**.
2. Read what the dialog shows: the proposal's title, its summary if the call
   discloses it, the applicants as far as the call shows them, and the requested
   resources.
3. If you have no conflict, tick **I confirm the declaration above** and choose
   **Accept assignment**. The proposal opens to you.
4. If you have one, choose **Report a conflict**, select its type and describe
   it. You cannot accept the assignment while the conflict stands.

The confirmation and its time are kept with your review, and you are not asked
again when you submit. If the call managers dismiss or waive the conflict you
reported, you still confirm the declaration when you accept.

## Finding your assigned proposals

Open **My reviews** from the sidebar. The page opens on the **Tasks** tab, which
lists everything waiting for you; the **Reviews** tab lists every review assigned to you with its proposal, call, due date and
state, alongside your profile stats (Invitations / In progress / Completed /
Avg. review time). The other tabs are described under
[Review dashboard](reviewer-guide.md#review-dashboard).

![The Reviews tab of My reviews](../img/reviewer-dashboard-my-reviews.png)

Click a review in the **In review** state to open the proposal and start
evaluating.

## Evaluating a proposal

A review opens on the **Reviewer** view. The header shows the proposal name, the
state of your review, and the proposal's position in the call's workflow (for example
*Step 1 of 10: Administrative check*). The **Progress** panel on the right lets
you jump between sections and holds the **Submit review** and
**Decline review** actions.

If your review has no COI confirmation yet on a call that requires it — you
accepted before the call asked for it — a banner sits above the proposal —
*This call requires a conflict of interest declaration* — warning you that you
will have to confirm you have no conflict before the review can be submitted,
and advising you to decline now rather than read further if you do have one.

![Reviewer view of an assigned proposal](../img/reviewer-proposal-overview.png)

The sections you see mirror the call's configuration, so you evaluate exactly the
information the call manager expects reviewers to weigh:

- **Details overview** — call, round, deadline and applicant.
- **Project details** — name, summary, description, science fields with their shares, and duration.
- **Resource requests** — the offerings and quantities requested. When an
  offering asks its own questions on each request, expand the request to read
  the applicant's answers under **Request details**. As the offering's team on
  a per-offering assessment, you see only your own offering's requests.
- **Project team** — members and their roles.
- **Compliance checklist** — the applicant's answers, when the proposal was
  submitted under a compliance checklist.
- **Activity** — the proposal's activity.

![Project details section that a reviewer evaluates](../img/reviewer-proposal-project-details.png)

![Resource requests section that a reviewer evaluates](../img/reviewer-proposal-resource-requests.png)

To leave feedback on a specific field, click the **Add comment** action next to
it. Field-level comments are collected alongside your overall score when you
submit.

### Access to the proposal

Accepting an assignment is enough to open the proposal and its team — you do not
need a reviewer role on the call. You see the applicant details the call's
applicant data visibility settings expose to reviewers. Access lasts while your
review is in review or submitted; if the review is cancelled or expires, the
proposal is no longer available to you.

!!! note
    You do not see the proposal's **Awarded resources** — what the allocation
    decision grants is for the call managers and the providers. On a call that
    announces results together for the whole round, you also see the allocation
    decision as still in progress until the round's results are published, like
    the applicant does.

## Scoring and commenting

Click **Submit review** in the Progress panel to open the review dialog. It
collects your overall assessment:

![Submit review dialog with score, comments, notes and COI confirmation](../img/reviewer-submit-dialog.png)

- **Rate** — an overall score on the call's scale (1 to 5 unless the call
  sets another). How you give it depends on the scale: stars for whole points
  from 1 up to 10, a row of buttons for other scales of up to 11 scores (for
  example 0 to 5 in half points), and a number box for longer scales such as 0
  to 100. A typed score that is not on the scale is refused before it is saved,
  with the scale it must be on.

    ![Rate given with buttons on a scale from 0 to 5 in half points](../img/reviewer-submit-dialog-half-points.png)

    ![A typed score of 72.3 refused on a scale from 0 to 100 in steps of 0.5](../img/reviewer-submit-dialog-typed-score.png)

  When the
  review step names scoring criteria, the dialog asks you to **Rate each
  criterion** instead and shows the resulting **Overall score**: the
  criteria's average, weighted by the share each carries (shown next to a
  criterion's name when the shares differ). Every criterion must be rated
  before you can submit; until then **Submit review** is disabled with
  *Rate every criterion to submit*.
- **Comments** — public feedback, shared with the applicant after the decision.
- **Notes (not visible to user)** — private feedback for the call managers and
  panel only.
- **I confirm I have no conflict of interest with this proposal** — the COI
  confirmation toggle (only shown when you did not confirm it on accepting, see
  below). When
  the call has its own declaration text, it is shown under *By confirming you
  declare:* and the toggle reads **I confirm the declaration above**.

Together with the field-level comments — on the project title, summary, description,
duration, supporting documentation, resource requests and team — these make up your review.

## Confirming no conflict of interest before submitting

On a call that requires the confirmation you normally give it
[when accepting the assignment](#confirming-no-conflict-of-interest-when-accepting),
and the submit dialog does not ask again. A review without it — accepted before
the call asked for it, or assigned to you directly — asks for it here. Until the
toggle is on, **Submit review** stays
disabled and explains why — *Confirm absence of conflict of interest to submit*:

![Submit disabled with COI unchecked and tooltip](../img/reviewer-submit-disabled-coi-tooltip.png)

Switch **I confirm I have no conflict of interest with this proposal** on and the
**Submit review** button becomes active:

![COI confirmed and Submit review enabled](../img/reviewer-submit-enabled-coi-checked.png)

!!! note
    If you do have a conflict, do **not** confirm — decline the review and
    notify the call manager instead.

!!! warning
    Once submitted, a review cannot be edited. Make sure your score, comments and
    field-level notes are complete before submitting.

## Saving a draft vs submitting

The review dialog offers two ways to save:

- **Save as draft** — stores your score and comments without finalising. The
  review stays in the *In review* state so you can return and refine it. Draft
  saving is always available, even before you confirm the absence of a conflict.
- **Submit review** — finalises the review and moves it to the *Submitted*
  state. On COI-enabled steps this requires the confirmation toggle to be on.

**Decline review** in the Progress panel (rather than the dialog) rejects your
review after you confirm: the review moves to the *Rejected* state and the call
managers are notified. It does not return the proposal to the applicant. You can
give a **reason**, such as a conflict of interest you noticed later or a lack of
time. It is optional. The call team reads it with the review; the applicants do
not see it.

Your submitted review is your contribution to the call's review step. On calls
that ask the applicant to respond to the reviews, the applicant reads your
review without your private comment, and without your name unless the call
shows reviewer names to applicants.

## Panel review

Some calls add a **Panel review** step after expert review. Panel members
consolidate the individual expert reviews into a collective recommendation. The
panel step is owned by the **panel member** role and is completed on the proposal
itself; the contributions and steps waiting for you are listed on the **Tasks**
tab of your reviews page. A panel member does not receive individual
expert-review assignments. See
[Workflow configuration](workflow-configuration.md) for
how the panel step fits into the overall sequence.

## Working as a rapporteur

Some calls give panel members an **evaluator role** on individual proposals —
on the [Extreme Scale template](extreme-scale-template.md), two **rapporteurs**
per proposal, one of them the lead. The steps below follow that template; other
calls name their roles and steps differently.

### Getting assigned

A call manager assigns you to a proposal — on the Extreme Scale template, the
panel chair or vice-chair — and you receive an e-mail. The
proposal then appears on the **Evaluator roles** tab of your reviews page with
your role and whether you are the lead. If the call asks you to confirm that you
have no conflict of interest, choose **Confirm no conflict of interest** from
the row's actions menu first; the proposal opens to you after that.

![Evaluator roles tab](../img/reviewer-evaluator-roles.png)

You hold one evaluator role per proposal, and you are never shown to the
applicant. If a conflict of interest is recorded between you and the proposal,
you lose access to it until the call manager dismisses or waives the conflict;
if you are recused, your assignment is revoked and you are told.

### Questions and reviewer suggestions

While the questions step runs, the proposal shows your own contribution card.
Fill in the questions for the applicant in the step's form and **Submit
contribution**.

On the same step you can **Suggest a reviewer** for the scientific review: pick
a user, or enter an e-mail address for someone you cannot find, and add a
**Note** on their expertise. Your suggestions are listed with their status;
**Take back** removes one while it is still pending. The call manager decides
whom to invite to the reviewer pool. The applicant never sees suggestions.

![Suggesting a reviewer](../img/rapporteur-suggest-reviewer.png)

### Reading the earlier steps

From the individual reports onwards, the proposal shows a ***step*: inputs**
section with what the earlier steps produced: the questions, the reviews with the
reviewers' names, and the applicant's response. Of a technical assessment split
per partition you see its outcome; each partition's assessment stays with that
partition's team and the call managers.
Reviewers' private comments are never shown to you, and the call may conceal
who on the applicant team wrote the response.

![A rapporteur reading the inputs of the individual reports](../img/rapporteur-step-inputs.png)

### Individual and consolidated reports

Each rapporteur writes an **individual report** on their own contribution card;
the step is blind, so you do not read the other rapporteur's report until it is
an input of the next step. The **consolidated report** is a single
contribution, which only the lead rapporteur can write; on the Extreme Scale
template the lead also writes the **final feedback** after the committee
meeting.

The rapporteurs complete their own steps: once the contributions a step needs
are submitted, either rapporteur can **Complete step** on the proposal.

Once the consolidated report step is completed, a rapporteur or a call manager
can release it (and the final feedback likewise) to the applicant from the **Feedback to the applicant** section:
**Release to applicant**, optionally with an **Edited text** that the applicant
reads instead. A report is released once and cannot be changed afterwards.

### Starting from the report on an earlier proposal

When a proposal resubmits an earlier one, your form may start from the earlier report. The report and the feedback of the earlier decision are shown above the form, and a note under each answer says where it came from. Check every answer against the new proposal and change what no longer holds. Nothing is saved until you save the form.

![A consensus report that starts from the earlier one](../img/reviewer-earlier-report.png)

### Approving another expert's report

On some calls, such as those made from the AI for Science template, one of the
experts is named **lead expert** and writes a consensus report from everyone's
evaluations. The other experts approve it. When it is submitted you get a mail,
and an **Approve or return** task in the Expert workspace; the report also opens on the
proposal's page in the portal.

![An expert reading the report they are asked to approve](../img/expert-approve-report.png)

- **Approve** agrees with the report as it stands, and cannot be taken back.
- **Return with comments** sends it back to its author. Say what should change
  and, where it helps, comment on single questions: the author sees each
  comment beside its question. You are asked again once the report is revised.

If you were added after the others, submit your own evaluation first; the report opens
to you then.

## Related guides

- [Reviewer profile and invitations](reviewer-guide.md) — profile, pool invitations and the review dashboard
- [Reviewer management](reviewer-management.md) — pools, matching and assignment batches (manager side)
- [COI management](coi-management.md) — conflict types, severities and handling
- [Running the evaluation](call-manager-workflow.md) — driving proposals through the workflow
