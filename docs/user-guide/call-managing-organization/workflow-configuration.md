---
requires:
  - feature:marketplace.show_call_management_functionality
---

# Workflow configuration

A call's evaluation workflow is an ordered list of **call steps** that every submitted proposal walks through. The call manager decides which steps the call has, what each is called, in which order they run, who completes them, who contributes to them and what they read from earlier steps. A step is one of four **kinds**, and a call can use a kind as many times as its process needs — two assessments and a decision in a light call, or a dozen steps for a call with rapporteurs, peer review and a committee.

A lightweight call might use only an administrative check and an allocation decision. A competitive programme can add a technical assessment per partition, rapporteurs, peer review, a response to the reviews, reports and a committee meeting. For a ready-made example, create a call from the [Extreme Scale call template](extreme-scale-template.md): it sets up a thirteen-step evaluation with rapporteurs, three scientific reviews, a response to reviews, a consolidated report, a committee meeting and final feedback, followed by an extension request and a final report after the award, which you can then adapt.

This page covers configuring the workflow. Driving individual proposals through it is described in [Running the evaluation](call-manager-workflow.md).

## Step kinds

| Kind | What it is for | Outcomes it can use | Completed by default by |
|---|---|---|---|
| **Applicant action** | The applicant answers or acts, for example responds to the reviews or accepts the award | *Submitted*; *Accepted* / *Declined*; *Done* | Applicant |
| **Assignment** | Someone picks the people who act on the proposal later, for example the rapporteurs | *Done* | Call manager |
| **Assessment** | Assigned people assess the proposal: a technical assessment, a peer review, a report | *Reviewed*; *Feasible* / *Infeasible*; *Done*; per requested offering | Reviewer |
| **Decision** | One completer picks an outcome: an eligibility check, a panel recommendation, the allocation decision | *Approved* / *Declined*; *Eligible* / *Ineligible* | Call manager |

Each step picks one of its kind's **outcome sets**, shown in the step settings as **Outcomes**:

| Outcome set | Outcomes | Negative outcome |
|---|---|---|
| Eligibility | Eligible, Ineligible | Ineligible |
| Feasibility | Feasible, Infeasible | Infeasible |
| Approval | Approved, Declined | Declined |
| Acceptance | Accepted, Declined | Declined |
| Reviewed | Reviewed | — |
| Submitted | Submitted | — |
| Done | Done | — |
| Per requested offering | Each requested offering's team answers Accepted, Conditionally accepted or Rejected; the step is *Infeasible* if any offering rejected, *Feasible* otherwise | Infeasible |

A step's **name** and **description** are free text and can be changed at any time. Each step also has a **key**, made from its name when the step is created, which stays the same when the step is renamed: the API, call exports and the call import refer to steps by key. A step's kind and key cannot be changed once it exists; add a new step instead.

### Rules across a call's steps

- **Exactly one allocation decision.** One enabled decision step is the call's **allocation decision**: completing it with *Approved* settles the award. A call cannot be activated without one, the allocation decision cannot be disabled, and once a proposal has been submitted to the call the flag cannot move to another step.
- **A response step needs a decision after it.** An applicant step that reads earlier steps (a response to reviews) must be followed by an enabled decision step. The call refuses a configuration that would leave the response last.
- **Input steps come first.** A step can only read steps that come before it, and a step that a later one reads cannot be moved after it.
- **Removing a step removes it from the steps that read it.** A step listed as an input of later steps disappears from their input steps when it is deleted; the confirmation names those steps. Check the descriptions that mention the removed step too.
- **Assign an evaluator role before the steps its holders work on.** A step whose contributors or completer hold an evaluator role must come after the assignment step that assigns the role: the call refuses to add, move or enable a step, or import a call, that would put it the other way round. A role no assignment step assigns is allowed: the call managers assign it on each proposal's **Evaluators** section, and a proposal reaching a step whose role nobody holds gives them an *Assign evaluators* task.
- **Used steps are disabled, not deleted.** A step that a proposal has already walked cannot be removed; disable it instead.
- **Each proposal keeps the path it was submitted with.** The order of steps, which ones are enabled, the allocation decision and each step's input steps are fixed on a proposal when it is submitted. Reconfiguring a call affects proposals submitted afterwards; proposals already in evaluation carry on as they were. Step **durations** are the exception: a step reads its duration when it starts.

### Defaults on call creation

A new call starts with five steps:

| Step | Kind | Enabled |
|---|---|---|
| **Administrative check** | Decision (eligibility) | Yes |
| **Technical assessment** | Assessment (feasibility), contributed by the requested offerings' teams | No |
| **Expert review** | Assessment (reviewed), contributed by the assigned reviewers | No |
| **Panel review** | Decision (approval), completed by panel members | No |
| **Allocation decision** | Decision (approval), the allocation decision | Yes |

Enable, rename, reorder or remove them, and add others, to build the call's process. A new call has no **Award response** step; a call created from a template or imported from a file brings one where it has it — an applicant step right after the allocation decision that cancels the proposal when the applicant declines. To add one, use **Add award response** beside **Add** above the steps table; it is inserted right after the allocation decision. Disabling or deleting it lets the allocation decision allocate directly.

## Configuring workflow steps

**Performed by:** Call manager, call organiser or staff

1. Open the call's **Edit** page
2. Select the **Evaluation workflow** tab, then the **Steps & settings** sub-tab

The **Steps & settings** sub-tab sits next to **Evaluator roles**, **Panels**, **COI settings**, **Reviewer eligibility** and **Matching settings**. Its table lists the steps in order with their **Step** name, **Kind**, **Duration (days)**, **Responsible role** and **Transition**; steps that run alongside each other are grouped together, and the allocation decision carries a **Cannot be removed** badge. The table is not paginated: it always lists every step. Above it, a **Workflow check: …** line summarises the problems the call's configuration has, with **Open validation** leading to the call's **Validation** page. When the call has steps after the award, the table has a tab per phase: **Evaluation**, **Extension** and **Final report**. Expanding a row shows the rest of its configuration: description, outcomes, what a negative outcome does, its evaluators and contributors, input steps and flags. **Preview sequence** beneath the table visualises the proposal journey exactly as configured.

![Workflow steps configuration](../img/cm-workflow-steps-config.png)

- **Add** opens the **Add step** dialog. Pick the step's **Kind** first; the dialog then shows the settings that kind supports, a page at a time. A new step is appended at the end unless you give it a position, and it starts with its kind's default notification rules.
- Each row's actions menu offers **Configure**, **Move up**, **Move down**, **Enable** or **Disable**, and **Remove**. Choose **Configure** to open a step's settings.

![Add step dialog with the kind picker](../img/cm-add-step-dialog.png)

!!! warning
    Workflow steps stay editable while the call is in **Draft** or **Active**; the step table only becomes read-only once the call is **Archived**.

    Adding, removing, reordering, enabling or disabling a step, moving the allocation decision or changing a step's input steps does **not** retroactively change proposals already in flight: each proposal's path is fixed when it is submitted, so reconfiguring an active call means new submissions follow the new sequence while existing proposals continue on the one they were submitted under. Make structural changes before activation wherever you can.

    Per-step **durations** are the exception — a step reads its duration when it becomes active, so adjusting one still affects steps a proposal has not reached yet.

### The step dialog

The **Add step** and **Configure** dialogs adapt to the step's kind and show its settings on pages; a page the kind has no settings for is left out:

| Page | Settings |
|---|---|
| **Basics** | Name, description, **Step enabled**, **Runs**, **Allocation decision**, **Decide automatically**, **What stops an unsuitable proposal** |
| **Participants** | **Responsible role**, **Assigns roles**, **Contributors**, **One contribution per requested offering**, **Only the lead of this role contributes**, **Can be handed to**, minimum and maximum contributions, conflict-of-interest confirmation |
| **Outcome and review** | **Outcomes**, **On a negative outcome**, **Minimum reviewers**, **Minimum score threshold**, **Criteria**, **Evaluation tracks**, **Blind review**, checklist |
| **Inputs and visibility** | **Input steps**, **Applicant visible**, release of the report, **Collect reviewer suggestions**, **Allow requesting changes**, **Start from the report on the earlier proposal** (see [Resubmissions](#resubmissions)), **Status labels** |
| **Timing** | Estimated duration, transition mode, **Runs alongside the previous step**, **Runs once per round**, **Run only when**, **Allocation timing**, **Days before the project ends** |

**Configure** ends on a **Check** page that reads back what will be saved. The mail a step sends is set apart from its settings, with the step's **Notifications** action (see [Notification rules](#notification-rules)).

![Configure step: the Check page](../img/cm-step-config-check.png)

For a **decision** such as the administrative check, the pages show the name and description, the outcomes, what a negative outcome does, the estimated duration, responsible role, transition mode and an optional checklist.

![Configure step: the Basics page](../img/cm-step-config-dialog.png)

For an **assessment** such as expert review, they add the contributors, the number of contributions needed, the minimum score threshold, scoring criteria, blind review, conflict-of-interest confirmation, input steps, and whether the step's report is released to the applicant or collects reviewer suggestions.

![Configure step: the Outcome and review page with scoring criteria](../img/cm-step-config-review.png)

The contributors and conflict-of-interest confirmation are on the **Participants** page:

![Configure step: the Participants page](../img/cm-step-config-coi.png)

### Per-step settings

Every step has these settings:

| Setting | Meaning |
|---|---|
| **Name**, **Description** | What the step is called everywhere in the portal, and what it is for. |
| **Step enabled** | A disabled step is skipped by proposals submitted while it is disabled. |
| **Outcomes** | The step's outcome set (see [Step kinds](#step-kinds)). |
| **On a negative outcome** | Shown when the outcome set has a negative outcome: **Reject the proposal** (default), **Cancel the proposal**, or **Continue to the next step**. |
| **Estimated duration (days)** | Deadline for completing the step. Optional — when unset, the step has no deadline. Counts working days when the organization's [working calendar](working-calendar.md) does, and a round can give the step its own duration or a fixed due date (see [A round's schedule](working-calendar.md#a-rounds-schedule)). |
| **Responsible role** | Who completes the step: Call manager, Offering manager, Reviewer, Panel member, **Panel chair or vice-chair** (marked on the call's **Team** tab), Applicant, or the holders of an **Evaluator role** of the call (pick the role in the field that appears). |
| **Transition mode options** | **Advance immediately on completion** moves to the next step as soon as the step is completed; **Hold for manual advance** parks the proposal so a manager advances it explicitly. |
| **Checklist**, **Checklist required** | An evaluation form for the step, and whether it must be answered before the step can be completed. |
| **Input steps** | Earlier steps whose work this step reads (see [Input steps](#input-steps)). |
| **Approved by the contributors of** | One of the input steps, whose other contributors approve this step's contribution before the step completes (see [Approval by the other evaluators](#approval-by-the-other-evaluators)). |
| **Runs** | The phase the step belongs to: **In the evaluation** (default), **In an extension request**, which the team of an accepted proposal asks for as often as needed, or **In the closing (final report)**. The first step of an extension or closing sets **Days before the project ends**. |
| **Runs alongside the previous step** | Starts the step together with the one before it; the next step starts when both have ended. |
| **Run only when** | Runs the step only when an earlier step ended with chosen outcomes, or when the scores its contributions gave lie more than a number of points apart, or for proposals on chosen [evaluation tracks](#evaluation-tracks); otherwise proposals skip it. |
| **Allow requesting changes** | Whoever acts on the step may send the proposal back to the applicant for changes while it stays at the step. Only on assessment and decision steps, and not on the allocation decision or a step that runs once per round. |
| **Applicant visible** | Whether the applicant sees this step by name on their progress tracker. Off by default: while an invisible step is the current one the applicant sees only that the proposal is in review, and once it has passed it leaves no trace on their tracker at all. Call managers and evaluators always see every step. |
| **Status labels** | Optional wording for what each audience's lists and dashboards call the step (see [Status labels](#status-labels)). |

Settings that depend on the kind:

| Kind | Settings |
|---|---|
| **Assignment** | **Assigns roles** — the evaluator roles the step fills; **Conflict of interest confirmation** |
| **Assessment** | **Contributors**; **One contribution per requested offering** (with **Allow conditional acceptance**); **Additional assessments by the offering’s team**; **Minimum contributions** and **Maximum contributions**; **Can be handed to**; **Minimum score threshold**; **Criteria**; **Blind review**; **Conflict of interest confirmation** (with its **Conflict-of-interest declaration**); **Release the report to the applicant**; **Collect reviewer suggestions**; **Runs once per round** |
| **Decision** | **Minimum reviewers**; **Minimum score threshold**; **Evaluation tracks** (see [Evaluation tracks](#evaluation-tracks)); **Allocation decision**; **Allocation timing** and **Decide automatically** (on the allocation decision); **Runs once per round** |

On the allocation decision, **Allocation timing** chooses between **On decision**, which starts allocation immediately, and **Fixed date**, which defers it to the round's allocation date. **Decide automatically** awards the proposal as requested as soon as it reaches the step; the call managers decide only when the award cannot be made automatically. **What stops an unsuitable proposal** then chooses the guard: **An earlier step that can reject the proposal** (the default) needs an enabled assessment or decision before it that can end the proposal; **The provider fulfilling each order** needs instead that someone at the provider acts on every order an award places — every accepted offering of the call is a helpdesk offering or has its orders reviewed by the provider. See [Example: a paid self-service call](paid-self-service-example.md#why-the-provider-is-the-guard).

**Runs once per round** makes a step a round step, such as a committee meeting after the cut-off: the call managers open it for the round's proposals together from the round's steps, its contributors each write one round report covering their proposals, and it is completed for the round, never on one proposal. A round step needs evaluation to start at the round cut-off, and is never the allocation decision or a per-offering step.

!!! note
    **Transition** governs only whether advancing needs a second manual action after a human completes the step. It never decides the outcome from review scores — **Minimum contributions**, **Minimum reviewers** and **Minimum score threshold** remain completion gates that a human must clear.

Some settings in more detail:

- **Minimum contributions / Minimum reviewers / Minimum score threshold** — completion gates; the step cannot complete with a positive outcome until enough contributions or reviews are submitted and the average score clears the threshold. A **Declined** outcome is never blocked (see [Completing or rejecting a step](call-manager-workflow.md#completing-or-rejecting-a-step)).
- **Blind review** — evaluators cannot see each other's assessments.
- **Conflict of interest confirmation** — reviewers must confirm they have no conflict with the proposal when they **accept** its assignment; the full proposal opens to them only then. A review that has no confirmation asks for it before it can be submitted. On an assignment step, a new evaluator role holder gets no access until they confirm (see [Conflict of interest management](coi-management.md)).
- **Applicant visible** — off by default; while an invisible step runs, the applicant sees it only under the name of its stage (see [Viewing workflow progress](#for-applicants)).

![Configure step: the Inputs and visibility page](../img/cm-step-config-assessment.png)

### Scoring criteria

Every review of a call is scored on the call's **Review score scale** (see
[Creating a call](creating-a-call.md)): 1 to 5 in whole points unless the call
sets another, such as 0 to 5 in half points or 0 to 100. When the review step
names scoring **criteria** (for example *Excellence*, *Impact*, *Quality of
implementation*), the reviewer rates each criterion and the overall score is
derived from them: their average weighted by each criterion's **Weight**,
rounded half up to the nearest score of the scale. A review cannot be submitted
until every criterion is rated. Without criteria the reviewer gives the overall
score directly.

A **Minimum score threshold** is on the same scale. A review that has not been
rated yet counts in no average: the step's average score is that of the rated
reviews.

Weights are relative to the step's other criteria (1–100); the step's settings
show each criterion's resulting **Share**, and reviewers see it next to the
criterion's name when the weights differ. Once a reviewer has scored the
criteria, or submitted a review in the step, the criteria and their weights
are fixed: they can be reordered, but not renamed, added, removed or
reweighted. The proposal and review exports carry a column per criterion.

### Contributors

An assessment step's work is kept as **contributions**: one per contributor, or one per requested offering. Each contribution has its own outcome, comment and answers to the step's checklist, so two contributors never overwrite each other. **Contributors** says who contributes:

| Contributors | Who contributes |
|---|---|
| **Whoever completes the step** | No separate contributors; the completer's own answers are the step's work. |
| **The team of each requested offering** | The offering managers of each offering the proposal requests. |
| **Assigned reviewers** | The reviewers assigned to the proposal through assignment batches; each review is a contribution. |
| **Holders of an evaluator role** | The current holders of one of the call's evaluator roles on this proposal, for example its rapporteurs. |
| **Call managers**, **Call reviewers**, **Panel members** | Everyone holding that role on the call. |
| **Panel chair and vice-chair** | The call's panel chair and vice-chair. |

- **One contribution per requested offering** gives each requested offering its own slot when the step starts — the technical assessment per partition. Only that offering's team can fill it in. With the **Per requested offering** outcome set, each team answers *Accepted*, *Conditionally accepted* (with the conditions) or *Rejected*, and the last answer completes the step. Combine it with **On a negative outcome: Continue to the next step** to let a proposal carry on after one partition rejected it; the allocation decision then shows each offering's outcome and conditions.
- **Minimum contributions** is a completion gate: the step cannot be completed with a positive outcome until that many contributions are submitted. **Maximum contributions** is checked when a contribution is submitted.
- **Completing a step below its minimum.** Exceptionally, a call manager completes a step short of its minimum with a reason; see [Completing a step without all it asks for](call-manager-workflow.md#completing-a-step-without-all-it-asks-for).
- **Only the lead of this role contributes** limits the contributors of a step to the lead holder of its evaluator role, for example the Lead Rapporteur writing the consolidated report. It needs a role that **Has a lead**, and the role keeps its lead while a step relies on it.
- **The minimum stays within reach.** With an evaluator role as contributors, the minimum cannot exceed the role's **Maximum holders**, or one on a step only the lead contributes to; the call refuses it rather than let proposals wait at the step for good. For the same reason a role's maximum cannot drop below the minimum of a step its holders contribute to: lower the step's minimum first.
- **Can be handed to** lets whoever holds a contribution, or a call manager, hand it on: **Nobody** (default), **Anyone with a role on the slot's offering** on a per-offering step, or **Holders of** another evaluator role. The person it is handed to accepts or declines it, and then fills it in alone while its holders read it; the holder can take it back. See [Handing on a contribution](call-manager-workflow.md#contributions-and-the-technical-assessment-per-partition).
- **Blind review** keeps contributors from reading each other's contributions.
- Call managers can send a submitted contribution back to its contributor with **Request changes** and a message; its answers are kept and it counts again once resubmitted.
- Completing or rejecting a step withdraws its open contributions; a step that lapses expires them.

### Evaluator roles

An **evaluator role** is a role a person holds on one proposal, such as *Lead rapporteur* or *Rapporteur*. Holders are not part of the applicant team: they never see the applicant team's mail, are never added to the awarded project, and the applicant team never learns who they are.

Define the roles under **Evaluation workflow → Evaluator roles**:

| Field | Meaning |
|---|---|
| **Name**, **Description** | The role as evaluators and call managers see it. |
| **Who may hold it** | **Panel members of the call**, **Members of the proposal's panel**, **The chair of the proposal's panel**, **Reviewers of the call**, **Call managers of the call**, **Reviewers who submitted a review of the proposal**, or **Any user**. |
| **Required holders** | An assignment step for the role completes once this many are assigned. |
| **Maximum holders** | Per proposal. Leave empty for no limit. |
| **Has a lead** | One holder is marked as the lead, for example the rapporteur who writes the consolidated report. |

![Evaluator roles of a call](../img/cm-evaluator-roles.png)

Then use the roles in the steps:

- an **assignment** step lists the roles it fills under **Assigns roles** — one step can fill several, for example a lead and a second rapporteur;
- a step whose **Responsible role** is an evaluator role is completed by its holders;
- an assessment whose **Contributors** are an evaluator role takes one contribution from each holder.

Holders are assigned on each proposal's **Evaluators** section (see [Assigning evaluators](call-manager-workflow.md#assigning-evaluators)).

Rules that apply to every holder:

- **One evaluator role per person per proposal.** Someone who holds one role on a proposal cannot be given another on the same proposal. A revoked holder may be given another role.
- **One assignment step can fill several roles.** List them under **Assigns roles**; the step completes once each role has its required holders, and its lead where the role has one.
- **A conflict of interest removes access.** A pending or recused conflict of interest between a holder and the proposal stops their access and their part in the steps at once, whenever it was recorded. Dismissing or waiving the conflict gives it back; recusing also revokes the assignment.
- **Conflict-of-interest confirmation.** On an assignment step with **Conflict of interest confirmation**, a new holder gets no access until they confirm that they have no conflict.
- Members of the applicant team, ineligible users and users with a recorded conflict cannot be assigned.

A role that no enabled step assigns, takes contributions from or is completed by is marked **Not used by any enabled step** under **Evaluator roles**, and proposals do not ask for its holders. A role is used by naming it: as **Assigns roles** on an assignment step, as the **Responsible role** of a step its holders complete, as the **Contributors** of a step they contribute to, and as a notification recipient. A role that was ever assigned, or that a step or rule uses, cannot be deleted.

### Domain panels and their chairs

Under **Evaluation workflow → Panels** a call defines its domain panels: the science domains and sub-domains each covers, its members (chosen from the call's panel members) and its chair, one of the members. A proposal goes to the panel covering its primary science field when its evaluation starts, and an evaluator role whose **Who may hold it** is **The chair of the proposal's panel** is held by that panel's chair.

Where the chair is named depends on where the call names its team (the **Team** tab):

- **The same team for every round**: the panel's **Edit** dialog sets one **Chair** for every round.
- **A team per round**: each round has its own chair of the panel, as it has its own panel members. A different person may chair the same panel in the next cut-off, and the chair of one round chairs nothing in another. The **Chair per round** column lists each round's chair, and the panel's **Set chair for a round** action names one: pick the round, then one of the panel's members. Leaving **Chair** empty clears the round's seat.

![Panels of a call whose team is per round, with each round's chair](../img/cm-panels-round-chairs.png)

![Setting a panel's chair for one round](../img/cm-panel-set-round-chair.png)

A round's chair must:

- sit on the panel;
- hold the panel member role on that round (granted on the round's team);
- on a call that requires expert contracts, have a contract signed for that round.

The seat is cleared when the round's panel member role is revoked or the person leaves the panel. A chair who is replaced or cleared loses the evaluator roles held as the panel's chair on that round's proposals. **Copy team from** copies another round's panel chairs to the rounds that name none. When the call's team moves to per round, each panel's chair becomes its chair in the rounds named that they hold the role for; when it moves back to the call, the chair of the panel's first round chairs it for every round.

### Proposals no panel covers

When no panel of the call covers a proposal's primary science field, or the proposal names no science field, it is evaluated without a panel, and nobody can take the roles held through one until you choose it:

- Everyone who manages the call gets a **Choose the proposal's panel** task under **My tasks** (or on the **Tasks** tab of **My reviews**). It opens the proposal's **Project details**, where the pencil button in the **Panel** row sets the panel. The task is due with the step that is running, and goes away once a panel is set or the allocation is decided.
- The proposal's **Activity** says that it was not routed to any panel, and names the science field none covers. The applicants do not see this entry.

On a call that evaluates its proposals together after the cut-off, this happens when the evaluation starts, not when a proposal is submitted. A call without panels asks for none.

### Additional assessments

By default an offering has one assessment on a step with **One contribution per requested offering**, shared by its team. Switch on **Additional assessments by the offering’s team**, on the **Participants** page of the step dialog, to let members of the team each add an assessment of their own beside it.

![Configure step: additional assessments switched on](../img/cm-step-additional-assessments.png)

When several assessments of an offering are submitted, whoever completes the step picks the one that stands, and the step waits for that. See [Several assessments of one offering](call-manager-workflow.md#several-assessments-of-one-offering).

### Input steps

A step can read what earlier steps produced for the same proposal: list them under **Input steps**. The step's people then see an **inputs** section on the proposal with the input steps' submitted contributions, answers and reviews.

- Those overseeing the call always read the inputs; otherwise whoever holds the step's work — its contributors and completer — reads them once the step has started, and afterwards. A revoked holder, or one with a standing conflict of interest, reads nothing.
- An offering team reads only its own offering's slot of a per-offering input.
- An evaluator reads a per-offering input step's outcome, not each offering's assessment.
- On an **applicant step**, the applicant team reads the inputs in an applicant-safe form: reviews without their private comments and without reviewer names (unless the call shows reviewer identities), and the submitted contributions of input steps without the contributors' names.

!!! warning
    Choosing a step as an input of an applicant step shows the applicant every submitted contribution of that step. Pick the input steps of a response step accordingly.

**Response to reviews.** An applicant step with the **Submitted** outcome set and input steps is a response step: the applicant reads the reviews and questions it lists, fills in the step's form and submits the response. The whole applicant team reads the submitted response; later steps that list the response step as an input read it too, as the individual and consolidated reports do in the Extreme Scale template. If the response step lapses unanswered, it is completed as *No response* and the workflow moves on.

### Approval by the other evaluators

An assessment step whose report one person writes from the work of several, such as a consensus report, can have the others approve it. Under **Approved by the contributors of**, choose the input step they contributed to. The setting appears on a step that has input steps and **Maximum contributions** set to 1, takes no contribution per offering and does not run once per round.

- Once the report is submitted, everyone else who contributed to that input step is asked to approve it, by mail and in their tasks, each with a due date of their own. The author is never asked, nor is anyone with a standing conflict of interest.
- An approver either approves the report or returns it with comments. A returned report goes back to its author, who revises it and submits it again; everyone is then asked anew. There is no limit on the number of rounds.
- An evaluator added to the input step meanwhile approves too, once their own evaluation is submitted. They have the evaluation step's duration for it, counted from when they take it on, and do not read the report until then.
- On an input step with **Blind review**, the author and the approvers read each other's labels, such as *Reviewer 2*, instead of names.
- The step waits past its deadline: nobody approves by letting a date pass. Once it is late, or nobody is left to approve, the call managers get a task to resolve it.
- The applicant never sees the approvals or the comments.
- When a proposal skipped the input step, its report needs no approval.

### Evaluation tracks

Tracks send proposals of one call down different paths: a resubmission may skip the expert evaluation, say, and a proposal with EU funding priority may go from the technical assessment straight to the decision.

1. On the decision step that sorts the proposals, usually the administrative check, add the tracks under **Evaluation tracks** on the **Outcome and review** page. One of them is the default.
2. On each later step that is not for everyone, set **Run only when** to that step, **Decided by** to **The track it assigns**, and pick the tracks. A step without a condition runs on every track.

![Evaluation tracks on the administrative check](../img/cm-evaluation-tracks.png)

To let the proposals of a track go first, give it a **Priority**: 1 comes before 2, and tracks without one come last. The priority orders the round's [Ranking](round-rankings.md#ranking-and-meeting-notes) and its CSV export, and **Allocate in submission order** in the round's **⋮** menu, where these proposals draw on the budget first. It does not change the ranks. A change of priority also applies to proposals already submitted.

Where the priorities put some tracks before others, the allocation decision carries a **priority** badge in the workflow **Diagram**. Its tooltip and the step's summary name the tracks that go first. The **Check** page of the step that assigns the tracks lists each track with its priority.

One step of a call assigns tracks. It cannot be the allocation decision, a step that runs once per round, or a step after the award. A track that a proposal takes can be renamed but not removed.

A **Minimum score threshold** on the allocation decision does not apply to a proposal whose track skipped every step that scores it.

Whoever completes the step picks the track (see [Choosing the evaluation track](call-manager-workflow.md#choosing-the-evaluation-track)). The call team and the evaluators see it; the applicant does not. Other changes to the tracks apply to proposals submitted afterwards.

### Resubmissions

A report can start from the one written on an earlier proposal. On an assessment step whose report one person writes, turn on **Start from the report on the earlier proposal**, on the **Inputs and visibility** page. Applicants can then name the proposal they resubmit (see [Confirming a resubmission](call-manager-workflow.md#confirming-a-resubmission)).

![Starting a step from the earlier report](../img/cm-start-from-earlier-report.png)

- The step's form starts from the answers the same step gave the earlier proposal. Questions are matched by their text and type, and a question without a match stays empty. So does a score given on another scale, and a question the applicant reads whose earlier answer was hidden from them. Nothing is saved until the expert saves the form.
- The earlier report and the feedback of the earlier decision are shown beside the form, without the names of the earlier evaluators and without files. An evaluator with a conflict of interest on the earlier proposal sees neither.
- On a call with [evaluation tracks](#evaluation-tracks), tick **Resubmissions** for the track that a confirmed resubmission takes unless someone picks another.

Applicants can name proposals of the same call. To accept those of other calls too, add them to **Earlier calls** in the call's **General configuration**, tab **Evaluation**. You can add calls you manage, as the evaluators of this call come to read their reports. Taking a call off the list ends that for proposals already linked to it. The list is not copied when you duplicate or export the call.

### Releasing a report

An assessment step with **Release the report to the applicant** produces a report the applicant can be given, such as the consolidated report. It is on by default for a new assessment whose contributors are an evaluator role with **Maximum contributions** set to 1.

Once the step is completed, its completer or a call manager releases the report from the proposal — see [Releasing the consolidated report](call-manager-workflow.md#releasing-the-consolidated-report). Switching the setting off takes a released report back from the applicant.

### Collecting reviewer suggestions

An assessment step can **Collect reviewer suggestions** when its **Contributors** and its **Responsible role** are both the holders of an evaluator role. While it runs, each holder suggests reviewers for the proposal, and call managers invite the suggested people to the reviewer pool from there. See [Reviewer suggestions](call-manager-workflow.md#reviewer-suggestions).

The applicant team never sees suggestions or who made them.

### Notification rules

Each step sends e-mail according to its notification rules. A new step gets its kind's defaults: a reminder a day before the deadline and a notice on expiry to the completer and the call managers, and for applicant steps a notice to the applicant when the step starts and a reminder before it lapses. Rules can name the holders of an evaluator role as recipients.

To manage them, open **Notifications** in the actions of the step's row. The dialog lists the step's mails, each with its event, its audience, whether it is enabled and whose wording it is sent in. **Add rule** adds one. Each mail offers **See the mail**, **Edit the rule**, **Change the wording** and **Delete**.

![The Notifications dialog of a step](../img/cm-step-notifications.png)

An opened mail has three pages along its top: **Preview** shows it as it would be sent, **Rule** sets its event, audience and whether it is enabled, and **Wording** sets its text. Each page saves on its own. Leaving a page with changes you have not saved, for another page, with **All mails** or by closing the dialog, asks first.

![The Rule page of a mail](../img/cm-step-notification-rule.png)

The **Notifications** tab of the call's **Validation** page shows every step's mails together. Opening a mail there opens the same dialog on that mail. A mail the call sends without a rule, listed under **Other mail**, opens on its own page instead. Whoever may view the call but not change it sees only the previews. Rules are also available through the API, at `/api/call-workflow-step-notification-rules/`, and are carried by call export, import and duplication.

### Switching a mail off for this call

**Other mail**, on the **Notifications** tab of the call's **Validation** page, lists the mails sent without a rule, such as the one on a submitted proposal. The switch under **Sent** stops a mail for this call alone, for everyone it would go to, and other calls keep sending it. Mail about a step is switched off by its rule instead.

![The other mails of a call, one of them switched off](../img/cm-call-mail-switches.png)

- A mail switched off for the whole portal is not sent on any call, and its switch cannot be used.
- A mail switched off keeps its wording for when it is switched on again.
- What was not sent is recorded as **Switched off** among the round's sent emails.
- The person it was meant for still finds a mail not sent among their own notifications in the portal, marked as disabled.
- Copying, exporting and importing a call keep the switches.

### Mailing the conditions of an award

When a technical assessment accepts an offering **conditionally** and the proposal is awarded it, the conditions are mailed once the applicant can see the award: when they are asked to accept it, or when the proposal is accepted. Each such offering has a mail of its own. If results are published with the round, nothing is sent before that.

Only the conditions of a step visible to applicants are mailed. Those of an internal step stay with the call's team.

| Who | How they receive it | Where it is set |
|-----|---------------------|-----------------|
| The applicant | Recipient | — |
| The provider | Recipient | **Contact email** of the offering, in its row on the call's **Resources** tab; its managers when left empty |
| The call's office | Copy | **Contact email of the call office**, in the call's **General configuration**, tab **Applicants**; nobody when left empty |
| Others on the proposal's team | Copy | **Copied on mail to the applicant**, on the same tab |

Everyone the mail goes to sees the other addresses, so that they can settle the conditions by replying to all. Exports of the call leave both contact addresses out.

### Wording a mail for this call

Each mail a call sends uses the portal's wording until you give it the call's own. Open **Change the wording** on a mail in the step's **Notifications** dialog. Its tabs are **Subject**, **Plain text message**, **HTML message**, **Available variables** and **Preview**. **Preview** shows the mail as the call would send it, on an example proposal that names no real person. Click **Save for this step** or **Save for this call** when the wording is ready.

The invitation to review for the call always uses the portal's wording, as it goes to any address a call manager enters.

#### Wording a mail for one step

Opened from a step, the wording is for that step alone: ***step* only** is chosen above the editor, and the editor starts from the call's wording, if it has one. Use it, for example, to tell the applicant on **Response to Reviews** how many days they have to rebut. That step's mail is sent in its own wording for every event of the step, while the other steps keep the call's wording. To word the mail once for every step of the call, choose **Every step of this call** before you save. A mail is sent in the first of these that applies:

1. the step's own wording, for that step's mail;
2. the call's wording;
3. the portal's wording, which staff can change for the whole portal;
4. the wording shipped with Waldur.

![A step's own wording of its mail](../img/cm-mail-wording-step.png)

The step's **Notifications** dialog and the **Validation** page mark a mail the call words as **Customized**, and **Customized for this step** where the step words it itself.

![Rules of a step that words its mail itself, on the Notifications tab](../img/cm-mail-wording-notifications.png)

#### Using variables

A wording may use only the variables listed on **Available variables**, written as `{{ proposal_name }}`. It may also branch with `{% if %}`, loop with `{% for %}` and use filters such as `date`, `default` and `pluralize`. For example, the call's wording can treat one event apart:

```django
{% if trigger == "deadline_approaching" %}
"{{ step_name }}" is due on {{ deadline|date:"j F Y" }}, in {{ days_before }} day{{ days_before|pluralize }}.
{% else %}
"{{ step_name }}" has started for proposal "{{ proposal_name }}".
{% endif %}
```

When the call words the mail for every step, use `step_key` rather than `step_name` to treat one step apart: the key stays the same when the step is renamed. Saving refuses a name that is not a variable of the mail, such as a misspelt `{{ propsal_name }}`, even inside a branch the preview does not show. Without that check the mail would go out with a blank in its place. Only text you change is checked, so a wording saved before the check, or imported with another call, can still be switched off and previewed as it is.

![Saving refuses a name that is not a variable of the mail](../img/cm-mail-wording-unknown-variable.png)

The mail to the applicant carries no outcome or reason; if its wording names them, they stay empty.

#### Trying, switching off and copying a wording

**Send to me** mails the wording you are editing, on the example proposal, to your own address only, so you can check it in your mail client before saving. Its subject starts with **[Preview]**.

Once a wording is saved, **Send this call's wording** (or **Send this step's wording**) switches it off without deleting it: a step falls back to the call's wording, and the call to the portal's. **Reset to default** deletes it. Duplicating, exporting and importing a call carry its wording. A step's own wording goes only with the steps.

### Status labels

**Status labels** on the **Inputs and visibility** page set what a step is called on the proposal lists, step lists and dashboards of each audience: **Applicant**, **Evaluators**, **Call team** and **Offering teams**. For each audience you can word the step **While the step runs**, **While changes are requested** (when the step allows requesting changes), **Once the step has ended**, and per outcome as **Ended as** *outcome*. Every label is optional: an empty one keeps the label the portal shows today, and the call team's and offering teams' empty labels fall back to the evaluators'. Labels other than the applicant's may show counts of the step's work, for example `{submitted} of {expected} reviews submitted`. A step hidden from applicants cannot be labelled for them. Labels are shown as entered, so write them in the call's language.

## How proposals progress through the workflow

### On submission

When an applicant submits a proposal to a call with workflow steps configured:

1. A **step instance** is created for every call step, fixing the step's order, its input steps and the allocation decision for this proposal
2. Instances for enabled steps start as **Pending**; instances for disabled steps are marked **Skipped**
3. The first enabled step becomes **Active**. If that step has a duration set, its deadline is calculated from the duration; otherwise it has no deadline
4. The proposal state changes to **In review**

Steps 3 and 4 happen at once only when the call starts evaluation **on submission**, the default. When the call starts evaluation **at the round cut-off**, the proposal stays **Submitted** with every enabled step **Pending** until its round's cutoff date. An hourly job then activates the first enabled step of each such proposal and moves it to **In review**; the step's deadline counts from that moment, not from submission. See [When evaluation starts](call-rounds.md#when-evaluation-starts).

!!! note
    A proposal must have a project team before it can be submitted. If the call has no enabled steps at all, the proposal goes to **Submitted** rather than **In review**.

### Step completion

A user who may complete the active step completes it with an outcome, rejects the proposal at it, or — on a step held for manual advance — advances the workflow; see [Completing or rejecting a step](call-manager-workflow.md#completing-or-rejecting-a-step). Contributors submit their own contribution from the step's **contributions** section instead; a per-offering step completes itself once every requested offering has answered. Steps completed by the **Applicant** are acted on by the applicant: the award response offers **Accept award** and **Decline award**, a response step **Submit response**. Staff users can act on applicant steps as well, but must give a reason under **Why you answer for the applicant**; the applicant is told who answered on their behalf, and why.

Call managers can also complete one step for every proposal of a round at once — see [Completing a step for the whole round](round-rankings.md#completing-a-step-for-the-whole-round).

A negative outcome — **Ineligible**, **Infeasible** or **Declined** — does what the step's **On a negative outcome** says: reject the proposal, cancel it, or continue to the next step. The default award response cancels the proposal when the applicant declines.

When the last enabled step completes with a positive outcome, the proposal is **Accepted**, the project and its awarded resources are provisioned, and the approving user is recorded.

### Step statuses

| Status | Meaning |
|---|---|
| **Pending** | Not yet reached in the workflow |
| **In progress** | Current step, work under way |
| **Completed** | Step finished with a recorded outcome |
| **Overdue** | Deadline passed before the step was completed |
| **Skipped** | Step was disabled for this call when the proposal was submitted |
| **Withdrawn** | Step was stopped while running alongside a step whose outcome ended the workflow |

A contribution has its own status: **Pending**, **In progress**, **Submitted**, **Declined**, **Withdrawn** (withdrawn by a call manager, or closed when the step was decided or the contributor joined the applicant team), **Expired** (the step ended before it was submitted) or **Paused** (while the step runs, its contributor no longer holds the role or has a conflict of interest; it comes back if they regain their standing).

### Deadline handling

A step's deadline comes from the round's schedule: its duration counted on the
organization's [working calendar](working-calendar.md), or a fixed due date set for
the round. With working days counted, a deadline falls at the end of a working day in
the organization's time zone.

Deadlines are enforced automatically. An hourly job checks active steps against their deadlines:

- When a step's deadline passes, the step is marked **Overdue** and records an **Expired** outcome
- A response step that lapses is completed as **No response** instead, and the workflow moves on
- The workflow then **advances to the next enabled step**
- If the overdue step was the last enabled step, the **proposal is rejected**

!!! warning
    Expiry is enforced, not advisory. An overdue step can no longer be completed — attempting to complete it fails. Set **Duration** only where the deadline should carry that consequence, and leave it unset for steps that should wait indefinitely.

## Viewing workflow progress

### For applicants

Applicants see a timeline on the proposal page showing its progress, starting from submission. Only steps marked **Applicant visible** are named there — the setting is off by default, so a call that has not turned it on for any step shows the applicant the coarse Submission → Review → Decision tracker instead of the evaluation steps.

While an invisible step is the current one, it appears under the name of its stage rather than its own — **Decision** for the allocation decision, **Awaiting your response** for the award response, **Evaluation** for any other step — so the tracker still shows where the proposal has got to; once it has passed, it leaves no trace. Steps that were not reached because of an earlier rejection are struck through and marked **Not reached**. The timeline appears once the proposal leaves draft state; calls without a configured workflow fall back to the coarse tracker as well.

A short line under the tracker says what is happening — the expected decision date where the step has a deadline, or that the applicant's own confirmation is needed on an award response.

### For call managers

Call managers see the same timeline with full details — each step's status, responsible role, date and recorded outcome. The **Proposals** list on the call manage page also carries a **Step** column showing each proposal's current step and its responsible role (see [Running the evaluation](call-manager-workflow.md#the-proposals-list)).

### For reviewers and evaluators

Reviewers open their assigned reviews from the **Reviews** page. The current workflow step is shown on the individual review page as a badge reading "Step *n* of *N*", not on the reviews list itself. Holders of an evaluator role find their proposals on the **Evaluator roles** tab of the same page.

![The Tasks tab of My reviews](../img/reviewer-tasks.png)

## Evaluation checklists

Each workflow step can have an attached **checklist** — a structured form filled in during evaluation. A step can use the portal's shared checklists and those of the call's own organization (see [Shared and organization checklists](checklists-and-forms.md#shared-and-organization-checklists)). Checklists support many [question types](checklists-and-forms.md#supported-question-types), including yes/no, single and multiple select, text and rich text, numbers, dates, file uploads, ratings and Likert scales, with conditional visibility. On a step with contributors, each contribution has its own answers.

For example:

- **Administrative check** checklist: "Is institution eligible?" (yes/no), "Rejection reason" (conditional text)
- **Technical assessment** checklist: "Is proposal feasible?" (yes/no), "Assessment notes" (text area)
- **Response to reviews** checklist: "Response to the reviewers' comments" (rich text)
- **Allocation decision** checklist: "Decision" (single select), "Allocation notes" (text area)

The **Checklist required** toggle controls how strictly the checklist is enforced:

- **Required** — the step cannot be completed until every required question is answered. This is the checklist **gate** (see [Completing or rejecting a step](call-manager-workflow.md#completing-or-rejecting-a-step)).
- **Advisory** (toggle off) — the checklist is available to record structured input but never blocks completion.

A technical-assessment checklist, for example, pairs a single-select decision question with a free-text rationale — in the demo call, *Technical feasibility decision* (**Feasible – sufficient resources** / **Feasible with conditions** / **Not feasible**) and *Assessment rationale*.

See [Checklists and forms](checklists-and-forms.md) for details on configuring evaluation checklists. The forms of a call's steps can be edited in the [Call designer app](call-designer-app.md#step-forms).
