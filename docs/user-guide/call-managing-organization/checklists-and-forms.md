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
| **Text input** | Single-line short text | — |
| **Text area** | Multi-line long text | — |
| **Number** | Numeric input (integer or decimal) | Optional min/max value |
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
| **Rich text** | Formatted long text | Optional character limit |
| **Repeating group** | A block of questions answered once per row | Optional minimum and maximum rows, column totals and columns that differ in every row |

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

A question inside a group takes a plain value: text, number, date, selection,
yes/no, email, URL, phone number, country or year. Files, ratings and Likert
scales cannot be placed in a group. Questions inside a group cannot show or hide
other questions, or be shown or hidden by them, and they trigger no review of
their own: set a review trigger on the group instead.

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
compliance) and workflow step forms. Add them as questions of these types. The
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

The respondent sees the limit next to the upload area. A file with more pages,
or one that cannot be read as a PDF or needs a password to open, is refused
when the form is saved, and the message names the file:

![A 4-page PDF refused with the message naming the file and the limit](../img/checklist-pdf-page-limit-refused.png)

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

## Conditional visibility (question dependencies)

Questions can be shown or hidden based on answers to other questions, enabling dynamic forms.

### Setting up conditional visibility

1. Create the base question (the one that controls visibility)
2. Create the dependent question
3. Add a **dependency** linking the dependent question to the base question
4. Configure:
    - **Depends on question**: The base question
    - **Required answer value**: The answer that makes the dependent question visible
    - **Operator**: How to compare (equals, not equals, contains, in list, not in list)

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
Evaluation checklists for individual workflow steps are attached in each step's
settings instead (see [Workflow configuration](workflow-configuration.md)).

When a proposal is created, the system automatically creates a checklist completion record for that proposal. Submitters must answer all required questions before submitting.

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
