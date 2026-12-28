---
requires:
  - feature:marketplace.show_call_management_functionality
---

# Call forms app

**Performed by:** Call manager, call organizer

**Call forms** is a separate app where you edit the forms of your calls: the
**application form** that applicants fill in, and the **step forms** filled in
on the steps of the evaluation workflow.

## Opening the app

Open **Call forms** from the quick shortcuts menu. On a call's **Edit** page,
the **Application form** tabs say that the questions are edited in Call forms,
and **Edit in Call forms** opens the app on that call's application form; the
notice is shown only when the call has a form, you may change the call and you
are offered the app. Staff decide
who is offered it under **Administration → User interface → Micro-apps** (see
[Offering a micro-app to selected users](../staff-users/feature-rollout.md#offering-a-micro-app-to-selected-users)).

Pick the call at the top of the page. The list holds the draft and active calls
you may change; archived calls are read-only and are not listed. The menu on the
left switches between **Application form**, **Project details fields**, **Step
forms** and [Form checks](#form-checks).

## Editing a form

A form opens as an outline next to a settings panel.

![The application form outline with a question open in the settings panel](../img/call-forms-application-form.png)

- **The outline** shows the form in the order it is filled in: sections,
  [repeating groups](checklists-and-forms.md#repeating-groups) with their
  columns, [titles, instructions](checklists-and-forms.md#titles-instructions-and-sections)
  and questions. Badges show each question's answer type and whether it is
  **Required**, **Conditional** (shown only under a condition) or **Answered**.
- **The settings panel** opens when you click an item, and holds the same
  settings as the question editor described in [Checklists and forms](checklists-and-forms.md).
  **Save changes** keeps the change (**Confirm** on a new item), **Cancel**
  drops it, and **Delete** removes the item after asking. Deleting a section
  keeps its questions in the form, outside any section; deleting a repeating
  group deletes its columns.
- **Add** adds a question, title, instructions or section. A new question,
  title or instructions goes into the selected section, or into the section of
  the selected item. A new section always goes at the top level of the form.

On the application form, the outline also shows the parts every application
has, marked **Built in**: **Project details** before the form, **Resource
requests** and **Project team** after it. They are not edited in the outline.
**Settings** on the Project details card opens
[Project details fields](#project-details-fields), and on the Resource requests
card it opens the call's **Resources** tab in the portal (see
[Offerings](call-resources-and-team.md#offerings)). The Project team card has
no settings.

### Moving questions

Drag an item by its handle to move it: within the form, into a section, between
sections or out of a section. Moving a section moves its questions with it. A
repeating group's columns stay in their group. To move an item with the
keyboard, focus its handle, press **Space** or **Enter**, move it with the up
and down arrow keys, which also take it into and out of sections, and press
**Space** or **Enter** again to drop it. **Escape**, or moving the focus away,
cancels. Screen readers announce where it is. In the outline, the up and down
arrow keys, **Home** and **End** move between items; in the settings panel,
**Escape** works as **Cancel**.

The whole new order is saved at once. If a move is refused, for example because
a section is shown only under an answer to the question you dropped into it,
the outline goes back to the order it had and a message says why.

If you leave a question with unsaved changes, by choosing another item, **Add**,
**Cancel**, another page or another call, by starting another form, or by
moving it into or out of a section, you are asked whether to discard them
(**Discard changes** or **Keep editing**). Closing the browser tab warns you
too.

### Previewing as the applicant

**Preview**, next to **Settings** above the settings panel, shows the selected
item as applicants see it: a question, or a whole section or repeating group,
together with the questions whose answers show it and those it shows in turn.
Unsaved changes in the settings appear in the preview straight away. Answers you
try in it show and hide questions as they would on the real form; nothing is
saved or uploaded, and **Reset** clears them.

**Preview the whole application**, under the preview, opens the whole form in
the order applicants fill it in, each section as a card of its own. Try answers
in it the same way, across all sections. The form stands between the parts every
application has: **Project details**, with the fields the call asks for,
**Resource requests** and **Project team**. You can fill in Project details and
choose from the call's resource templates; adding other resources or team
members needs a real application. On a step's form, **Preview the whole form**
shows the form alone.

To see what happens to an application after it is submitted, use the call's dry
run (see
[Checking the workflow before activation](call-activation.md#checking-the-workflow-before-activation)).

### Forms you cannot change here

A form that is not the call's own, such as one other calls or the whole portal
also use, is **shared**. Only staff can change it, so for you it shows *This
form is shared* instead of the editor. You can still see its questions with
**Preview the whole application** (**Preview the whole form** on a step). Staff
can edit every form, shared ones included.

### Forms people have answered

Once people have answered a form, a notice above the outline says how many
submissions have answers, drafts included, and a question with answers says
*People have answered this question* in its settings. You can still change the
wording and user guidance, rename options and add new ones, and add optional
questions. What stays as it is:

- An answered question keeps its answer type, its limits and its repeating
  group. Its options cannot be removed or put in another order, and it cannot
  be deleted: **Delete** is unavailable and says why.
- The conditions of answered and required questions stay as they are, and so
  do those of a section that holds one. Nothing can be deleted that would
  remove such a condition, or a conditional section that holds such a question.
- No question can be made required, a new one included.
- Questions can still be moved, except an answered or required question into
  or out of a section that is shown only under a condition.
- Answers given while a question was hidden from the applicant stay hidden: the
  question, or a hidden section that holds it, keeps the setting, and such a
  section cannot be deleted (see
  [Answers hidden from the applicant](checklists-and-forms.md#answers-hidden-from-the-applicant)).

Staff can make all of these changes except deleting a question that has
answers, and they do not see the notice.

## Starting the application form

A call can use a shared form or have a form of its own. **New form** gives the
call a form of its own, which you can then edit:

![The New form dialog, starting from a template](../img/call-forms-new-form.png)

| Start from | What the call gets |
|---|---|
| **From a template** | a copy of a form shared by the portal or by your organization |
| **From another call** | a copy of the application form of another call you manage |
| **Blank form** | a form with no questions |

The **Name** follows the source you choose until you type your own. If a form
the call can use already has that name, the call's name is added to it. The
copy belongs to this call: changing it changes no other call, and the source
stays as it is.

Where the dialog opens:

- **New form**, when the call has no form yet.
- **Replace form**, next to **Add** on a form you can edit.
- **Start another form**, on a shared form. **Make a copy**, next to it,
  copies the shared form without the dialog; the copy has the shared form's
  name with the call's name added. Staff, who can edit a shared form, find
  **Make a copy** next to **Replace form**.

The dialog is called **New form** whichever button opens it, and **Create form**
starts the form.

![A shared application form with Make a copy and Start another form](../img/call-forms-shared-form.png)

Replacing a form, **Make a copy** included, asks first. A shared form is only
detached: the other calls and the portal keep it. The call's own form is
deleted with its questions, unless one of the call's steps uses it too; the
question then names those steps. If
someone else gave the call another form in the meantime, nothing is replaced
and the page shows the form the call has now.

The application form can no longer be started or replaced once the call has
proposals. The page then offers no such actions: a shared form says the call
can no longer switch to a copy of its own, and a call without a form says that
a form can no longer be chosen.

## Project details fields

**Project details fields** sets what the first part of every application asks
for, the same settings as the call's **Application form → Project details
fields** tab in the portal. **Name** and **Project duration in days** are always
required. Use the edit button on a row to set **Summary**, **Description**,
**Science fields** or **Supporting documentation** to **Required**, **Optional**
or **Not asked**. The **Supporting documentation formats** row sets the file
formats applicants may upload supporting documents in; with none ticked, every
format is allowed. While documents are **Required**, the **Minimum number of
documents** row sets how many an application needs. Each row also says what the field is used for, such as
reviewer matching or exports, and warns when a field that automatic reviewer
matching uses is **Not asked**.

Applicants see a change on their form straight away. Once the call has
proposals, a field can no longer be made required and formats can be added but
not removed; a call that accepts every format keeps accepting every format. The
minimum number of documents can be lowered but not raised. A
warning icon on a field's row says why it is limited, and the formats say so
above their boxes. If a change is refused, the reason shows
under the field. What each setting means is described in
[Application form](application-form.md#project-details-fields).

## Step forms

**Step forms** lists the steps of the call's
[evaluation workflow](workflow-configuration.md) in the order they run, with the
form of each step. The number next to the menu entry is how many steps have a
form.

![Step forms: the workflow steps with their forms](../img/call-forms-step-forms.png)

| On a step | Meaning |
|---|---|
| **Required to complete the step** | the step's required questions must be answered before the step can be completed |
| **Advisory** | the step can be completed without answering the form |
| **No form** | the step has no form |
| **Off** | the step is switched off; it stays in the list |

A **Shared** badge marks a form that is not the call's own, such as one other
calls or the whole portal also use (see
[Forms you cannot change here](#forms-you-cannot-change-here)). A lock marks a
step that proposals have reached: its form holds their answers, so it can no
longer be replaced, and a step without a form can no longer get one.

Click a step to open its page, under its own address. A step's form opens in
the same outline and settings panel as the application form, without the
built-in parts. Shared forms are read-only here too, and the rules for answered
forms apply in the same way.

![A step form used by another step of the call](../img/call-forms-step-form.png)

When the same form is also used by other steps of the call, or as its
application form, a notice above the outline names them: a change made here
changes the form for all of them.

### Starting a step's form

A step can get a form of its own here, as the application form can. The dialog
starts it **From a template**, a step form shared by the portal or by your
organization; **From another step**, the form of a step of this call or of
another call of the organization that you may change, this call first; or as a
**Blank form**. It opens from:

- **Add a form**, on a step without a form, in the list and on the step's page.
- **Replace form**, next to **Add** on a form you can edit.
- **Start another form**, on a shared form. **Make a copy**, next to it, copies
  the shared form without the dialog.
- **Make a copy for this step**, next to **Add** when other places of the call
  use the form: the step then has a copy of its own and the others keep the
  form.

Replacing a step's form, **Make a copy** and **Make a copy for this step**
included, asks first. A shared form is only detached. The step's own form is
deleted with its questions, unless another step of the call or the application
form uses it too, or someone has already filled it in; then it is only
detached. Where another step or the application form uses it, the question
names them. If someone else gave the step another form in the meantime, nothing
is replaced and the page shows the form the step has now.

Once proposals reach a step, its form can no longer be added or replaced, and
the step's page says so. This goes step by step: the steps proposals have not
reached yet can still change.

To have a step use an existing shared form as it is, or to make its form
required or advisory (**Checklist required**), use the call's **Steps &
settings** in the portal. Every row and every step's page link to it (see
[Evaluation checklists](workflow-configuration.md#evaluation-checklists)).

## Form checks

**Form checks** lists mistakes in the call's forms that only show once people
fill them in. Warnings point out a question asked twice, an empty form or
section, a file question that accepts any file, *Yes* or *No* offered as a
multi-select, or a question hidden from the applicant in a step form the
applicant fills in. Notes point out, for
example, a required form without a required question, or questions left outside
the sections. None of them stops the call from being activated.

![Form checks: the findings in a call's forms, grouped by severity](../img/call-forms-form-checks.png)

The findings are grouped by severity, and **Show** opens the question, or the
form, to fix. The number next to the menu entry counts the findings that are
not notes. The checks read only the forms the call owns; forms other calls use
too are left to staff. They run again after each save, move or delete.

The same findings are on the call's **Validation → Check** tab in the portal;
notes show there once **Show notes** is switched on. **Open in Call forms**, in
a finding's menu, leads here. It is unavailable for an archived call, or when
you may not change the call or are not offered the app (see
[Checking the workflow before activation](call-activation.md#checking-the-workflow-before-activation)).
