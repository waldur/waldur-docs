---
requires:
  - feature:marketplace.show_call_management_functionality
---

# Expert contracts and pre-assigned experts

**Performed by:** Call manager

Some offices may give external experts (panel chairs, panel members, rapporteurs and reviewers)
access to proposals only once a contract with each expert is signed. Waldur keeps those
contracts in the call. With the call set to require them, you can name experts before their
contracts are signed. Each expert's access opens once both parties have signed.

## Turning the requirement on

On the call's **General configuration** tab, under **Panel and experts**, turn on
**Experts need a signed contract**. The requirement is off by default. Call managers and the
offering managers who give technical assessments never need a contract.

## Pre-assigning experts

With the requirement on, assign experts as usual:

- add panel members and reviewers on the **Team** tab, for the whole call or for each round;
- set the panel chair and vice-chair;
- assign evaluator roles, such as rapporteurs, on a proposal with **Assign evaluator**.

An expert without a signed contract covering the round is still assigned. The assignment shows
as **Waiting for contract** on the Team tab and in the evaluator assignment dialog.

While an assignment waits:

- the expert sees none of the round's proposals, panel lists, rankings or discussions through
  it, and opening one returns an error, just as for someone with no role on the call;
- the expert gets no mail about it, and is not counted as a holder when Waldur checks whether a
  role or a step is staffed;
- a waiting reviewer is in the call's reviewer pool but is offered no assignments, and cannot be
  given a review;
- a waiting evaluator, such as a rapporteur, does not count toward the holders the assignment
  step needs.

## Recording contracts and signatures

Open the call's **Expert contracts** tab.

- **Add expert contract** records a contract for one round (cut-off) or for the whole call. A
  contract for the whole call covers every round; one for a round covers that round only.
- Each contract has two signature dates: **Signed by the expert** and **Signed by the call
  office**. Record each one when it comes in; a date cannot be in the future. The contract
  counts as signed once both are recorded, on the later of the two dates.
- The **Experts** table lists every expert with an assignment on the call, one row per round.
  It shows what the expert was named for, the contract covering it, both signature dates, and
  whether the expert is still waiting. It follows the round filter of the contracts table, and
  **Waiting only** shows just the experts still waiting. The row shows the contract that puts
  the round in effect: a signed contract for the round or for the whole call, marked
  **Whole call**, before one still being signed. **Record signature** on a row opens that
  contract to add the missing date, or adds a contract for the round when there is none. A
  contract for the whole call opens every round once both have signed.

## What happens when the second signature is recorded

Recording the second signature activates every waiting assignment the contract covers, for
that expert only. Another expert's access never waits on this one. At that moment:

- the expert can open the proposals and panel material their roles give access to;
- the expert receives one email listing what they were named for;
- the call's activity log records the activation and who recorded the signature.

Clearing a signature date or deleting the contract takes the access away again. The assignments
stay, waiting for a contract again.

## What the expert sees

| Before both signatures                                  | After both signatures                    |
|---------------------------------------------------------|------------------------------------------|
| No proposals of the round, no panel material            | The proposals and material of their roles |
| Evaluator roles listed as waiting for the contract      | Evaluator roles active, conflict-of-interest confirmation open |
| No mail about the assignment                            | One mail listing what opened             |

Without the requirement, nothing waits: a role opens at once, as before.
