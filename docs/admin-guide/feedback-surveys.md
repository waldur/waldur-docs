# Feedback surveys

A feedback survey asks your users a few questions in a prompt shown after they log in, for example a yearly satisfaction survey. The answers stay in Waldur, linked to the user and their organization, and support staff browse them in the feedback logs.

You build a survey and its questions together in one wizard, then Waldur shows it to its audience during a time window.

## Who can do what

| Role | Can |
|---|---|
| Staff, Support | Create, edit and delete surveys, and read all answers |
| Other users | Answer the surveys they are asked, and nothing else |

## Survey list

Go to **Support > Communication > Feedback** and open the **Surveys** tab. Each survey's status shows whether users are being asked:

- **Open**: the survey is active and inside its window.
- **Scheduled**: the survey is active, and its window has not started yet.
- **Closed**: the window has ended, or the survey is not active.

![Feedback surveys list](img/feedback-surveys/feedback-surveys-list.png)

A survey's row menu edits or removes it, or opens its results.

## Create a survey

Click **Add**. The wizard has four steps: **Details**, **Questions**, **Audience & schedule** and **Review**. **Next** stays disabled until the step is complete, and its tooltip says what is missing. **Back** returns to an earlier step without losing what you entered.

### 1. Details

![Details step](img/feedback-surveys/feedback-wizard-details.png)

- **Name**: the prompt's title.
- **Intro**: Markdown shown above the questions. Tell respondents that staff will see who answered.

### 2. Questions

![Questions step](img/feedback-surveys/feedback-wizard-questions.png)

Click **Add question** to write a question. The list shows each question's type, and badges for **Required** questions and **Conditional** ones, which are shown depending on another answer. A question's row menu edits it, moves it up or down, or deletes it.

To reuse an earlier round, pick a survey in **Copy questions from another survey**. Its questions are added after the ones already in the list; a question whose text is already there is skipped, because each question needs its own text.

A survey needs at least one question and has at most 100.

![Adding a rating question](img/feedback-surveys/feedback-question-form.png)

For each question you set:

- **Question**: the text users see, and optional **User guidance** shown with it.
- **Question type**. Every checklist question type except file uploads is available. These suit surveys best:
    - **Rating**: stars. **Max value** sets the number of stars (5 when empty) and **Min value** the lowest rating a user may give.
    - **Likert scale**: a 3, 5 or 7 point scale with labels for both ends, and optionally "N/A".
    - **Single select** and **Multi select**: options you define.
    - **Text area** for free comments.
- **Is required?**: whether the question must be answered before the user can submit.
- On the **Visibility** tab, a condition on the answer to another question in this survey. The question stays hidden until that answer is given.

Tick **Create another** to keep the dialog open for the next question.

Keep the survey short: a handful of questions is answered far more often than a long form.

### 3. Audience & schedule

![Audience and schedule step](img/feedback-surveys/feedback-wizard-audience.png)

| Field | Meaning |
|---|---|
| Starts at, Ends at | The window in which users are asked |
| Audience rules | Who is asked (see below) |
| Audience preview | How many users match, and **Check a user** to see whether one is in and why |
| Max prompts | How many times one user is asked at most (default 3) |
| Snooze days | How long the prompt stays hidden after it is shown or postponed (default 3) |
| Active | Untick to pause the survey without changing its window |

Who is asked is set with rules, the same as for
[feedback collectors](feedback-collectors.md#audience-rules): a user who
matches any rule is asked, and a rule matches when all of its conditions do.
For example, a rule with **Roles** set to organization owner asks only
organization owners.

Staff and support users are asked only when a rule names them, such as a rule
with **User kind** set to **Staff**. A survey with no rules asks nobody.

### 4. Review

![Review step](img/feedback-surveys/feedback-wizard-review.png)

Check the summary and click **Create**. To change something, go **Back** to its step.

## Edit a survey

Choose **Edit** in the survey's row menu. The same wizard opens with the survey's values, and **Save** stores the changes.

Once anyone has been asked, the questions are locked: the **Questions** step says so and shows them read-only. Everything else, including the window and the audience, can still be changed. For a new round with different questions, create a new survey and copy the questions you want to keep.

## What users see

![Feedback prompt](img/feedback-surveys/feedback-prompt.png)

While the survey is open, a user in its audience sees the prompt after logging in, at most once per browser session. It never blocks navigation and never opens over the profile and terms of service form a user must complete first. If several surveys are open for a user, the one ending soonest is shown. Users can also answer with the keyboard; for a rating, Tab to the stars and choose with the arrow keys.

The prompt has three buttons:

- **Submit** saves the answers, once every required question is answered. The survey is not shown again, and the answer is logged in the event log.
- **Later**, or closing the prompt, keeps the answers given so far as a draft and asks again after the snooze days. The draft pre-fills the next prompt. An answer that isn't valid, such as a rating below the minimum, is left out of the draft.
- **Don't ask again** stops this survey for that user.

Showing the prompt also counts it against **Max prompts** and hides it for the snooze days, so several open tabs don't ask the same user repeatedly.

A user who was asked but did not answer becomes **Expired** once the survey ends, or once the last prompt's snooze has passed. Waldur checks this every hour.

## Read the results

Go to **Support > Logs > Feedback logs**, or choose **View results** in a survey's row menu to open the logs filtered to that survey.

![Feedback logs filtered to one survey](img/feedback-surveys/feedback-logs.png)

- The cards show the response rate (answered out of asked) and how many requests are answered, pending, dismissed and expired. They follow the filters.
- Filtered to one survey, a table shows each question's results: how many answered it, the mean of a rating, and the distribution of ratings, scale points and options. Only submitted answers count; drafts do not.
- Each row is one asked user, with their organization at the time they were first asked. Expand it to read the answers, including a pending user's draft.
- Filter by survey, state, organization and answered period.
- **Export** downloads the rows. Filtered to one survey, the export has a column per question; otherwise all answers share one column.

## Things to know

- Answers are not anonymous: staff and support see who answered and their organization. Say so in the intro.
- Questions are shown in one language; they are not translated.
- Each survey has its own questions. Copying questions from another survey copies them, so editing one survey never changes another.
- Deleting a survey deletes all of its answers.
