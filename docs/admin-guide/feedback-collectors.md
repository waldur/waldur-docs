# Feedback collectors and inbox

A feedback collector lets chosen users send feedback from any page of Waldur:
what works well, what is wrong, or an idea, with the page it is about and
optionally a screenshot. You decide who can send it, and you read and answer
what comes in from the feedback inbox. How users send feedback is described in
[Sending feedback](../user-guide/end-users/send-feedback.md).

## Who can do what

| Role | Can |
|---|---|
| Staff, Support | Create, edit and delete collectors, and read and triage all feedback |
| Users in a collector's audience | Send feedback, and follow their own under **My feedback** |
| Other users | Nothing: they don't see **Send feedback** |

## Create a collector

Go to **Support > Communication > Feedback** and open the **Collectors** tab.
Click **Add**. The wizard has three steps.

### 1. Details

- **Name**: for you, to tell collectors apart.
- **Description**: an internal note. Only staff and support see it.
- **Intro**: Markdown shown at the top of the feedback form, such as what you
  are testing.

### 2. Audience

Choose who can send feedback (see [Audience rules](#audience-rules)). Under
**Audience preview**, check how many users match, or pick a user in **Check a
user** to see whether they are in and why.

### 3. Settings & schedule

| Field | Meaning |
|---|---|
| Starts at, Ends at | When users can send feedback. Leave **Starts at** empty to start now, and **Ends at** empty to keep it open |
| Priority | When several collectors match a user, the highest priority wins; on a tie, the newest |
| Allow screenshots | Whether users can add a screenshot |
| Show the floating feedback button | Adds a button at the bottom right of every page. **Send feedback** in the user menu is always there |
| Active | Untick to pause the collector without changing its window |

Click **Create**. To change a collector later, choose **Edit** in its row menu.

## Audience rules

Collectors and [feedback surveys](feedback-surveys.md) choose their audience
the same way: with rules.

- A user who matches **any** rule is in the audience.
- A rule matches when **all** of its conditions do.
- With no rules, nobody is in the audience.

Click **Add rule**, then **Add condition** for each thing the user must have:

- **Roles**: a role such as organization owner or project manager. Together
  with **Organizations**, the role must be held within those organizations.
- **Organizations**: users of these organizations or their projects.
- **Offerings**: users of organizations that use one of these offerings.
- **Users**: these people, by name.
- **User kind**: **Staff**, **Support** or **Regular user**.
- **Email patterns**, **Affiliations**, **Identity sources**,
  **Nationalities**, **Organization types** and **Assurance levels**: what
  the user's identity provider tells Waldur about them.

For example, to reach project managers in one organization and anyone with a
university email address, add two rules:

1. **Roles**: Project manager, and **Organizations**: that organization.
2. **Email patterns**: `@university\.example$`.

To mean everyone, add one rule with **User kind** set to all three kinds.

## The feedback inbox

Go to **Support > Communication > Feedback**. The **Inbox** tab lists all
feedback. Filter it by state, sentiment, collector,
organization, page, tag, date sent, or whether it has a screenshot.

Expand a row to read the comment, see the screenshot, and see the page details
that came with it, such as the browser and the version of Waldur. **Open
page** takes you to the page the feedback is about.

### Triage feedback

Each row's menu has:

- **Set state**: **New**, **Triaged**, **Planned**, **Done**, **Won't fix**
  or **Duplicate**.
- **Edit tags and note**: tags and an internal note, which only staff and
  support see.
- **Mark as duplicate**: links the feedback to the one it repeats.
- **Close with a reply**: closes the feedback as **Done** or **Won't fix**, with a message the author sees
  in **My feedback**.
- **Escalate to support request**: creates a support request with the author
  as caller, and the comment, page details and screenshot attached. The row
  then links to it. You can escalate feedback once.

Select several rows to change them together.

## Things to know

- Feedback is not anonymous: staff and support see who sent it and from which
  organization.
- Passwords, tokens and keys are blacked out in screenshots before they leave
  the user's browser, and users can hide more themselves.
- Only the author, staff and support can open a screenshot.
- Screenshots of closed feedback are deleted after 180 days. To keep them
  longer or forever, change `FEEDBACK_SCREENSHOT_RETENTION_DAYS` (0 keeps
  them).
