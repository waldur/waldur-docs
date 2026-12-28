---
mentions:
  - feature:marketplace.show_call_management_functionality
  - feature:customer.show_onboarding
---

# Checklists and forms

Waldur uses a flexible checklist system to create customizable forms for proposals, compliance checks, and onboarding workflows. This guide covers how to configure and manage checklists within call management.

![Checklists under Administration → Compliance](../img/admin-compliance-checklists.png)

## Overview

Checklists in Waldur serve multiple purposes:

| Checklist Type | Purpose |
|---|---|
| **Proposal compliance** | Questions that proposal submitters must answer |
| **Workflow step evaluation** | The form evaluators (or the applicant, on an applicant step) fill in at a workflow step — see [Workflow configuration](workflow-configuration.md#evaluation-checklists) |
| **Resource request form** | Questions asked on each resource request for one offering of a call — see [Request questions per offering](#request-questions-per-offering) |
| **Offering compliance** | Compliance checks for service provider offerings |
| **Project compliance** | Compliance checks for projects |
| **Project metadata** | Additional project information collection |
| **Onboarding customer data** / **Onboarding intent/purpose data** | Data collection during organization onboarding |
| **Feedback survey** | Feedback surveys |

## Supported question types

Waldur supports 19 question types for building forms:

| Question Type | Description | Validation |
|---|---|---|
| **Yes/No** | Boolean with Yes/No/N/A options | — |
| **Text input** | Single-line short text | Optional minimum and maximum length |
| **Text area** | Multi-line long text | Optional minimum and maximum length |
| **Number** | Numeric input (integer or decimal) | Optional min/max value; optionally whole numbers only |
| **Date** | Date picker (YYYY-MM-DD) | Date format validation |
| **Date and time** | Date with time picker | DateTime format validation |
| **File** | Single file upload | Optional: allowed types, MIME types, max size, page limit for PDF files |
| **Multiple files** | Multi-file upload | Optional: allowed types, min and max count, max size, page limit for PDF files |
| **Single selection** | Dropdown with one selectable option | Options defined via Question Options |
| **Multiple selection** | Dropdown with multiple selectable options | Options defined via Question Options; optional min and max selections |
| **Phone number** | Phone number input | Phone format validation |
| **Year** | Year input | Optional min/max year |
| **Email** | Email address input | Email format validation |
| **URL** | URL input | URL format validation |
| **Country** | Country selector (ISO 3166) | Country code validation |
| **Rating** | Numeric rating scale | Configurable min/max (e.g., 1-5) |
| **Likert** | Agreement scale with labelled ends | 3, 5 or 7 points; optional N/A |
| **Rich text** | Formatted long text | Optional character limit; the respondent sees the count while typing |
| **Repeating group** | A block of questions answered once per row | Optional minimum and maximum rows, column totals and columns that differ in every row |

Changing a question's type clears the settings only its old type used, such as
a number's minimum and maximum, a text's length limits, a file's limits, or a group's rows and column
rules, and **Fill in from profile** if the new type does not take it. A review
or guidance trigger that no answer of the new type can match is cleared too. If
another question's condition on it could not match the new type, change or
remove that condition first. Once a question has answers, only staff can change
its type.

## Guidance text and links

**User guidance** is shown with a question to help the respondent answer it.
It takes Markdown, so it can link to a policy, a template or a contact:

```markdown
Read the [data management policy](https://example.org/data-policy) first.
Questions? Write to [support](mailto:support@example.org).
```

The respondent sees the links as links, and a web address written out in full
becomes one too. A web link opens in a new tab, so the form stays open with
any unsaved answers; an email link opens their mail program. Bold, italic,
lists, tables and code keep their formatting, and line breaks are kept as
typed. A heading shows as a plain line, an image as its description, and HTML
as the text typed. A link to anything but a web page, a mail address or a page
of the portal shows as plain text.

![Question guidance with a link to a policy and a mail link](../img/checklist-guidance-links-applicant.png)

The forms of a call can also hold three layout elements, which take no answer:
**Title**, **Instructions** and **Section**. See
[Titles, instructions and sections](#titles-instructions-and-sections).

## Repeating groups

A repeating group asks a block of questions as many times as the respondent
needs: one row per code, per previous allocation, per team member. Each row
answers every question of the group, and the answers of a row stay together.

To build one:

1. Add a question of type **Repeating group**. Set **Minimum rows** and
   **Maximum rows** if the form needs bounds. **User guidance** appears under
   the table.

    ![A repeating group question with its row bounds](../img/repeating-group-question-editor.png)

2. Add each question of the block, and choose the group under
   **Repeating group**. **Question order** orders the columns.
3. Mark a question **Is required in every row?** when no row may leave it empty.

    ![A question placed in the group, required in every row](../img/repeating-group-child-question.png)

The respondent sees the group as a table, with a column per question. **Add row**
adds a row and the bin icon removes one.

![An applicant's answer to a repeating group](../img/repeating-group-applicant-form.png)

A draft can hold rows that are still being filled in. A group counts as answered,
and a required group lets the form be submitted, only once it has at least its
minimum of rows (at least one) and every row answers each required question. An
invalid cell, such as a number below its minimum, is marked under the cell. If
the server refuses it, the message names the row and the question.

### Rules across rows

A group can also hold its rows to rules that look at a whole column. Both
name questions of the group, so set them by editing the group once its
questions exist:

- **Column totals**: the most the rows may add up to in a number column, such
  as shares that may not exceed 100%. Turn on **Exactly** when the rows must
  add up to the total. The question must have a **Min value** of 0 or more, so
  that no row can take back what another adds.
- **Different in every row**: questions whose answer may not repeat from row
  to row, such as a site or a code. Text compares without case or extra
  spaces, numbers by value, dates by the day, and selections by the options
  chosen.

![Group editor with a column total of exactly 100 and a column that must differ in every row](../img/checklist-group-row-rules-editor.png)

While answering, the form shows each column's running total under the rows and
flags a repeated answer in its cell:

![Rows adding up to 110 against a total of exactly 100, with a warning](../img/checklist-group-row-rules-over-total.png)

![A row repeating the site of row 1, flagged in its cell](../img/checklist-group-row-rules-duplicate.png)

A form whose rows go above a total or repeat an answer cannot be saved, not
even as a draft. A draft may fall short of an exact total, but the group counts
as answered only once the rows add up to it, so a required group holds back
submitting until then.

A question inside a group takes a plain value: text, rich text, number, date,
date and time, selection, yes/no, email, URL, phone number, country or year.
Files, ratings and Likert
scales cannot be placed in a group. Questions inside a group trigger no review
of their own: set a review trigger on the group instead.

### Questions shown only in some rows

A question inside a group can be shown or hidden like any other question (see
[Conditional visibility](#conditional-visibility-question-dependencies)), by
one of two kinds of answer:

- **A question outside the group** shows or hides it in every row, such as a
  "Core hours" column asked only of a project that runs in parallel.
- **Another question of the same group** shows or hides it row by row, by that
  row's own answer. Use this for an "Other: specify" asked only in a row whose
  type is *Other*, or for a sub-field asked only in the rows of the field it
  belongs to.

Set it on the question's **Visibility** tab: the questions of the same group are
listed with **(same row)** after their text. A question cannot depend on its
own group.

![An "Other: specify" asked only in the row whose technology is Other, and each research field row with its own sub-title](../img/repeating-group-row-conditions.png)

A question hidden in a row is not asked there and is not required there. Column
totals and columns that must differ count only the rows that show the question,
and reviews and exports leave out a question wherever it is hidden. When the
respondent changes a row so that it hides a question, the answer already typed
into it is dropped. A question hidden by an answer outside the group keeps what
was typed into it, as any hidden question does, but it is not read or exported.

A question outside the group cannot depend on a question inside it, and a
question of one group cannot depend on a question of another: their answers
are given row by row, so there is no single answer to depend on. So a
question that depends on another question of its group cannot leave the group
while it keeps that condition: remove the condition in the same edit. The
question it depends on can move out to the top level of the form, but not into
another group.

The proposal page shows a submitted group as a table:

![A submitted repeating group, read-only](../img/repeating-group-readonly.png)

Reviews, workflow step answers and exports show a group's answer one line per
row, each cell as *question: answer*. Exporting a call carries its groups and
their questions with it.

## Titles, instructions and sections

A long applicant or evaluation form reads better in parts. Three elements lay
it out without asking anything:

| Element | Shows |
|---|---|
| **Title** | A heading |
| **Instructions** | A block of text, such as how to fill in the next questions |
| **Section** | A heading with the questions placed in it below it |

They are offered in the forms of calls: the applicant form (proposal
compliance), workflow step forms and resource request forms. Add them as
questions of these types. The
title, the instructions or the section name is the question text, and **User
guidance** appears below it.

On the applicant form, each section is its own card with its own entry in
**Progress** (see
[Forms divided into sections](applicant-guide.md#forms-divided-into-sections)).
In a workflow step form, sections are headings inside the form's one card.

![An applicant form with a title, instructions and sections, each section as its own card](../img/layout-elements-applicant-form.png)

To put a question in a section, add the section first, then choose it under
**Section** when you add or edit the question. The field appears once the form
has a section. A section's questions are shown together under its heading, in
their question order, wherever the section stands in the form. Titles and
instructions can be placed in a section too, and so can a repeating group: its
own questions follow it there. Sections cannot be placed inside other sections.

![Choosing the section a question is shown under](../img/layout-elements-section-picker.png)

Layout elements are never answered, so:

- they cannot be required, trigger a review, or show guidance for an answer;
- they do not count towards the completion percentage, and never block
  submitting a proposal or completing a step;
- no question can be shown or hidden based on them.

A layout element can itself be shown or hidden based on other questions. A
hidden section hides its questions too: a required question in a hidden section
no longer has to be answered. A section cannot depend, directly or through
other questions, on a question inside it.

The compliance answers on a proposal, as call managers and reviewers read them,
keep the form's titles and sections as headings. Instructions are left out
there, and so are headings with no answers under them and questions hidden by
the applicant's other answers.

A workflow step's form keeps its layout elements when it is read-only. Question
counts, evaluation exports and contributors' submitted answers leave them out.
Exporting a call carries them with it, and keeps which section each question is
in.

## Export aliases and answers from the profile

Two settings of a question in the forms of a call help with what happens to
its answers. Neither is offered for a title, instructions or a section, or for
a question inside a repeating group.

**Export alias** heads the column of the question's answers in the
evaluations export, and in the resource requests sheet of the proposals
export, in place of the question text. Where the export puts a step's or a
form's name in front of the question, it stays in front of the alias. Only
these two exports use the alias. Rewording the question then
leaves the export's columns as they were, and two forms can give the same
column name to questions that ask the same thing. An alias is a short name of
up to 100 Latin letters (a–z), digits, hyphens and underscores, such as
`pi_name`, and no two questions of one form can have the same alias. In the
API, the answers to the question carry it as `question_export_alias`. A
question without one is headed by its text, as before. Duplicating a question within its form leaves the copy without the
alias; a copied form, and an exported call, keep it.

**Fill in from profile** suggests an answer from the profile of the person
filling in the form, for a **Text input**, **Text area**, **Email** or
**Phone number** question. Choose one of:

- **Full name**, **First name**, **Last name**, **Email**, **Phone number**,
  **Organization** or **Job title**, from the user's profile;
- **ORCID**, from the user's reviewer profile.

While the question has no answer, the applicant's form, and the form of a
workflow step, show the person's own value in the field. They can change it or
clear it, and nothing is saved until they save the form. Once they save the
form with the field cleared, it stays empty and is not filled in again. A
question already answered keeps its answer, and an empty profile value leaves the field empty.
Someone reading another person's form, or filling it in for them, never sees
their own values in it. The forms of resource requests fill nothing in, even
with the setting chosen.

## Answers filled in from an earlier step

A question in the form of a workflow step can start from the answer given at an
earlier step, so that nobody types it again. For example, the allocation
decision can start with the scores and the summary of the consolidated report.

1. Make the earlier step one of the step's
   [input steps](workflow-configuration.md#input-steps).
2. Open the question in the step's form, in the
   [Call designer app](call-designer-app.md#step-forms).
3. On the **General** tab, choose the question to read in **Fill in from an
   earlier step**, and save. The field is there only when an input step has a
   question that fits.

![Choosing the earlier question in Fill in from an earlier step](../img/call-designer-fill-in-from-step.png)

Whoever fills in the form finds the answer in the field, with a note naming the
step it comes from:

![A decision form with two answers filled in from the consolidated report](../img/cm-form-filled-in-answers.png)

- They can change or clear the answer. It is saved as theirs when they save the
  form, and the answer at the earlier step stays as it was.
- An answer cleared and saved stays empty: it is not filled in again.
- An answer already saved is never replaced, even if the earlier one changes
  later.
- Only submitted answers are read.

The two questions must be of the same type, except that a number and a rating
can fill in each other. Options of a select question are matched by their text.
Files, phone numbers, confirmations and repeating groups cannot be filled in.

The earlier step must have one answer to give:

- A step several people contribute to, such as individual reports, cannot be
  read.
- A step with one contribution per requested offering can fill in only the form
  of another such step, each offering from its own answer.
- The application form cannot be read this way. It can be used in a
  [condition](#conditions-on-an-earlier-form).
- An answer [hidden from the applicant](#answers-hidden-from-the-applicant)
  cannot fill in a question the applicant reads.

If a later change to the workflow breaks the setting, the call's checks report
it.

## Answers hidden from the applicant

Evaluators' answers can reach the applicant team: an applicant step, such as a
response to reviews, shows the submitted answers of the steps it reads; a step
configured to release its report shows the report's answers once released; and
a step shown to applicants lets them read its submitted answers when the call
shows reviews to submitters. All of the form's answers go with them.

To keep one question of such a form with the call team, such as a confidential
note next to the assessment the applicant will read, tick **Hide answers from
the applicant** when you add or edit it. The setting is offered in workflow
step forms only, for any question with an answer of its own, a repeating group
or a section. On a section it applies to every question in the section. A
question inside a repeating group follows its group.

The applicant team then never receives the answers to the question: not with
the inputs of an applicant step, not in a released report, not among the
answers of a step shown to applicants, and not in the proposal PDF. Files
attached to such an answer do not open for them either, unless the same file
is also in an answer they may read. Evaluators, the step's completer, call
managers and staff see every answer as before. Someone on the applicant team
always reads the evaluation as the applicant does, whatever other role they
hold on the call, and staff on the team too.

A question the applicant reads cannot depend on a hidden one, since whether it
is shown would give the hidden answer away. Hide it too, or drop the
condition. For the same reason a question that others depend on can only be
hidden together with them. Progress shown to the applicant team, such as the
count of unanswered required questions, leaves hidden questions out.

Once a hidden question has answers, a call manager can no longer show it to the
applicant: they cannot clear the setting, move the question out of a hidden
section, or delete or clear a hidden section that holds it. Staff can. A form
with hidden questions keeps the workflow step type until the setting is
cleared.

The applicant team reads its own answers on an applicant step, so the setting
hides nothing there. If the same form is also used on an evaluator step, the
answers given on that step are still hidden. The workflow checks, also shown on the
[Checks](call-designer-app.md#checks) page of the Call designer app, warn about
a hidden question in a form an applicant step uses. Exporting a call keeps the
setting.

## File upload configuration

For **File** and **Multiple files** question types, you can configure:

- **Allowed file extensions**: e.g., `.pdf`, `.doc`, `.docx`
- **Allowed MIME types**: e.g., `application/pdf`, `application/msword`
- **Maximum file size**: In megabytes
- **Minimum number of files**: For a required multiple files question. Fewer
  files may be saved in a draft, but the question counts as answered only once
  it has this many.
- **Maximum file count**: For multiple files type only
- **Maximum PDF pages**: The most pages an uploaded PDF may have. It can be set
  only when the question accepts PDF files alone: at least one of the allowed
  extensions and the allowed MIME types is set, the extensions are only `.pdf`,
  and the MIME types are only `application/pdf`.

![File question accepting only PDF files, with at most 3 pages](../img/checklist-pdf-page-limit-editor.png)

The respondent sees the limit next to the upload area. In the forms of a call,
a file is uploaded as soon as it is picked: a file with more pages, or one that
cannot be read as a PDF or needs a password to open, is refused then and not
added, and the message names the file:

![A 4-page PDF refused with the message naming the file and the limit](../img/checklist-pdf-page-limit-refused.png)

A file that is accepted shows **Uploaded, not saved yet** until the form is
saved.

!!! tip
    When both extensions and MIME types are specified, files must match both criteria for security.

## Limits on selections

A **Multiple selection** question can set how many options an answer chooses:

- **Maximum selections**: the most options an answer may choose. Once the
  respondent has chosen that many, the other options are disabled.
- **Minimum selections**: for a required question, the fewest options that
  count as an answer. Fewer may be saved in a draft, but the question counts as
  answered only once it has this many.

The minimum can be no more than the maximum, or than the number of options.

![Multiple selection question with a minimum of 1 and a maximum of 2 selections](../img/checklist-multi-select-limits-editor.png)

![Two options chosen, the others disabled, with the hint Choose 1 to 2 options](../img/checklist-multi-select-limits-applicant.png)

!!! tip
    For a plain yes-or-no answer, use the **Yes/No** type rather than a multiple
    selection with the options Yes and No. The editor warns when it sees one.

## Limits on text length and whole numbers

A **Text input** or **Text area** question can set how long an answer is:

- **Minimum length** (`min_length`): the fewest characters an answer may have,
  such as at least 200 for an abstract.
- **Maximum length** (`max_length`): the most characters an answer may have.

Either can be set alone, and the minimum can be no more than the maximum.
Spaces and line breaks count as characters. An answer outside the limits is
refused when the form is saved, with a message naming the limit, so a draft
cannot hold a text that is still too short. An empty answer can be saved, but
a question with a minimum length then counts as unanswered.

A **Number** question can accept **whole numbers only** (`integer_only`). A
decimal answer is refused when the form is saved. The minimum and maximum value
apply as before.

Both also apply to questions inside a repeating group, where the message names
the row.

A limit set or changed after people have answered is checked again when the
proposal is submitted. An answer that breaks it, required or not, stops the
submission until it is corrected. Once a question has answers, only staff can
change its limits.

!!! note
    The question editor does not offer these settings yet. Set them through the
    API, on the question (`/api/checklists-admin-questions/`), or with a call
    import.

## Questions required only under a condition

A question can be required only while the answer to another question meets a
condition, such as *Which ethical issues?* once *Are there ethical issues?* is
answered *Yes*. Unlike [conditional visibility](#conditional-visibility-question-dependencies),
the question is shown either way; while the condition is not met, it is
optional.

The condition has three parts:

- **The other question** (`required_when_question`): a question of the same
  form that takes an answer.
- **The operator** (`required_when_operator`): how its answer is compared, with
  the same operators as conditional visibility, including **Has any answer**.
- **The value** (`required_when_value`): what the answer is compared with. *Has
  any answer* needs none.

While the condition is met, the question counts as any required one: it is
listed among the unanswered required questions, and the form cannot be
submitted without it. An answer to a question that is itself hidden requires
nothing.

A question inside a repeating group can be required by a question outside the
group, in every row, or by another question of its own group, row by row. A
question outside the group cannot be required by one inside it.

A question is required either always or under a condition, not both. A title,
instructions or section cannot be required in either way. Once people have
answered the form, only staff can add or tighten such a condition; removing one
is always possible. A question the applicant reads cannot be required by an
answer [hidden from the applicant](#answers-hidden-from-the-applicant). If the
other question is deleted, the question becomes optional.

Copying a form, duplicating a call and exporting it keep the condition.

!!! note
    The question editor does not offer this setting yet. Set it through the
    API, on the question (`/api/checklists-admin-questions/`), or with a call
    import.

## Conditional visibility (question dependencies)

Questions can be shown or hidden based on answers to other questions, enabling dynamic forms.

### Setting up conditional visibility

1. Create the base question (the one that controls visibility)
2. Create the dependent question
3. On the dependent question's **Visibility** tab, choose **Add condition**
4. Configure:
    - **Depends on question**: The base question
    - **Condition**: How to compare: **Exact match**, **Not equal to**, **Text contains substring**, **Value exists in list**, **Value does not exist in list** or **Has any answer**; the choices depend on the base question's type
    - **Value**: The answer that makes the dependent question visible

### Dependency logic operators

When a question has multiple dependencies:

- **AND**: All dependencies must be satisfied for the question to be visible
- **OR**: At least one dependency must be satisfied

### Available comparison operators

| Operator | Description | Example |
|---|---|---|
| **Equals** | Exact match | Answer = "Yes" |
| **Not equals** | Inverse match | Answer ≠ "No" |
| **Contains** | Substring match | Answer contains "GPU" |
| **In list** | Value in set | Answer in ["Option A", "Option B"] |
| **Not in list** | Value not in set | Answer not in ["N/A"] |

!!! note
    The system prevents circular dependencies. If Question A depends on Question B, then Question B cannot depend on Question A (directly or through a chain).

### Conditions on an earlier form

A question in a workflow step's form can also depend on an answer given before
that step: in the application form or in the form of an earlier step. For
example, the decision asks which benchmark results are needed only when a
technical assessment recommended benchmarks.

In **Depends on question**, questions of earlier forms are listed with the name
of their form in brackets. The rest of the condition is set as above; for a yes
or no question, switch **Value** on for *Yes*.

![A condition on a question of the technical assessment](../img/call-designer-condition-earlier-form.png)

- Only submitted answers are read.
- When the earlier step has one contribution per requested offering, the
  condition is met if the answer for **any** offering matches. In the form of
  another such step, only the answer for the same offering counts.
- A step several people contribute to, such as individual reports, cannot be
  used, nor can a question inside a repeating group.
- Questions of the application form cannot depend on a step's form, because it
  is filled in first.

!!! warning
    A question the applicant sees because of an evaluator's answer tells them
    something about that answer. The call's checks warn about such conditions.
    An answer [hidden from the applicant](#answers-hidden-from-the-applicant)
    cannot be used for a question the applicant reads.

## Review trigger configuration

Questions can be configured to flag answers for review by call managers:

- **Review answer value**: The answer that triggers a review flag
- **Operator**: Comparison method (same operators as above)
- **Always requires review**: Flag for review regardless of answer

When a triggered answer is submitted, the checklist completion is marked as requiring review.

## Attaching checklists to calls { data-requires="feature:marketplace.show_call_management_functionality" }

**Performed by:** Call manager

1. Open the call's **Edit** page
2. Under **Call → General configuration**, on its **Compliance** tab, select a **Compliance checklist** (it can also be chosen when creating a blank call)
3. The selected checklist will be presented to all proposal submitters

The compliance checklist can only be changed while the call has no proposals.
To edit its questions, or to give the call a form of its own, use the
[Call designer app](call-designer-app.md).
Evaluation checklists for individual workflow steps are attached in each step's
settings instead (see [Workflow configuration](workflow-configuration.md)).

When a proposal is created, the system automatically creates a checklist completion record for that proposal. Submitters must answer all required questions before submitting.

## Request questions per offering

**Performed by:** Call manager

The compliance checklist is asked once per proposal. Questions that belong to
one resource request, such as the partition, node hours, number of jobs or
wall-clock time of an HPC request, are better asked on the request itself: a
**resource request form** (checklist type `resource_request`) is asked on each
resource request for one offering of the call, and every request keeps its own
answers. Use one when the questions differ from offering to offering, or when
a proposal can request the same offering more than once; keep questions about
the proposal as a whole in the compliance checklist.

To set one up:

1. Create the form under **Administration → Compliance → Checklists**, with
   **Checklist type** *Resource request form*. Like the other forms of a call,
   it can belong to the call's organization (see
   [Shared and organization checklists](#shared-and-organization-checklists))
   and can hold [titles, instructions and sections](#titles-instructions-and-sections).
2. Attach it to an offering of the call: on the call's **Resources** tab,
   expand the offering and choose the form under **Request questions** (see
   [Questions on each resource request](call-resources-and-team.md#questions-on-each-resource-request)).

Each offering of a call takes at most one form, and offerings without one ask
nothing. A form of another organization, or a form another call owns, cannot
be chosen. The form can be set, changed or cleared only while no proposal has
a request on that offering; after that it is fixed, so the answers already
given stay against the questions they answer. Duplicating or exporting a call
keeps each offering's form.

Applicants answer the questions in the resource request dialog (see
[Questions on a resource request](applicant-guide.md#questions-on-a-resource-request)).
A proposal with a required question unanswered on any request cannot be
submitted, and the refusal names the offering and the questions:

```text
Answer the required questions of the resource requests: GPU Partition (Node hours, Wall-clock time).
```

The answers are shown in the request's row on the proposal page, to whoever
may read the request: the call team, reviewers, and the offering's team on a
[per-offering assessment](workflow-configuration.md#per-step-settings), which
reads only its own offering's requests. They are also in the proposal PDF and
in the **Resource requests** sheet of the proposals export (see
[Data export](data-export.md#resource-requests-sheet)).

!!! note
    Existing compliance questions are not moved into request forms. If a
    call's compliance checklist already asks per-offering questions, the call
    manager decides whether to move them: add them to a resource request form,
    attach it to the offering, and remove them from the compliance checklist.
    A compliance checklist can be changed only while the call has no
    proposals, and a request form only while the offering has no requests.

## Checklist completion tracking { data-requires="feature:marketplace.show_call_management_functionality !feature:marketplace.call_only" }

For each proposal with an attached checklist:

- **Completion percentage**: Tracks how many questions have been answered
- **Review status**: Indicates if any answers require manager review
- **Review notes**: Managers can add notes after reviewing flagged answers

## Managing checklists (administrators)

Staff manage checklists under **Administration → Compliance → Checklists**:

1. **Create checklist**: Define name, type, description and, optionally, the **Organization** it belongs to (see below)
2. **Add questions**: Create questions with type, ordering, required flag, and guidance text
3. **Add options**: For selection types, add option labels with sort order
4. **Add dependencies**: Configure conditional visibility between questions
5. **Attach to calls**: Link the checklist to specific calls via call configuration

### Shared and organization checklists

A checklist either belongs to one organization or is shared by the whole
portal:

- **Organization checklist** — only that organization's calls can use it, and
  only its people see it. Use it for an evaluation form that is internal to one
  call-managing organization.
- **Shared** (no organization) — every call on the portal can use it.

Leave **Organization** empty for a shared checklist. A call created from a
template or imported from a file gets its own copies of the template's
evaluation forms, so editing them changes no other call.

!!! warning
    Modifying checklist questions after proposals have been submitted may affect existing answers. Consider creating a new checklist version for significant changes.

    A checklist, or a question, that already has answers cannot be deleted —
    deleting it would delete the answers with it. Detach the checklist from
    the call or step that uses it instead.
