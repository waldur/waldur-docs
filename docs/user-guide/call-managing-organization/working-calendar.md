---
requires:
  - feature:marketplace.show_call_management_functionality
---

# Working calendar and round schedule

A step's duration can count **working days**: weekends, public holidays and the
organization's closures are skipped, and a deadline falls at the end of a working
day in the organization's time zone. A five-day check that starts on Christmas Eve
in Luxembourg is then due at the end of Monday 4 January, not on 29 December.

The calendar belongs to the call-managing organization, so all of its calls count
the same way. Each round then has a **schedule**: when every step is planned to
start and be due, which a call manager can adjust for that round alone.

## Setting the organization's working calendar

**Performed by:** Organization owner or staff

Open the organization's **Call management** tab and its **Working calendar**
section. Owners and staff change the calendar there; the organization's call
organisers and call managers see it without the edit buttons.

![The Working calendar section of Call management](../img/working-calendar-settings.png)

| Setting | Meaning |
|---|---|
| **Count working days** | On: step durations count working days, and a deadline ends at the end of a working day. Off (the default): durations are calendar days from the moment a step starts, as before. |
| **Weekend days** | Weekdays that are not worked. Saturday and Sunday by default. |
| **Public holidays of** | The country, and optionally the **Region**, whose public holidays are not worked. Leave it empty for none. |
| **Closures** | Periods the organization does not work besides weekends and public holidays, such as a winter closure. |
| **Public holidays worked** | Public holidays the organization works anyway. |
| **Time zone** | The zone a deadline counted in working days ends in, at the end of its working day. |

A call can add **days off of its own** on top of the organization's (the call's
`extra_non_working_days` in the API). They count only for that call.

### Upcoming days off

**Upcoming days off**, at the top of the section, lists the days a deadline
skips in the coming year: each closure day and public holiday, less the public
holidays the organization works, with its weekday and name. Switch on
**Include weekends** to list the weekend days too. A call's own days off are not
in this list; they show on the call's calendar.

![The organization's upcoming days off](../img/working-calendar-days-off.png)

The same list is available from the API as
`GET /api/call-managing-organisations/{uuid}/days-off/` (`start`, `end` of at most
366 days, and `include_weekends`).

!!! note
    Changing the calendar does not move deadlines that are already running. The
    round's **Steps** tab lists the steps the new calendar would now date
    differently, and a call manager moves them with
    [Apply the schedule](#moving-running-deadlines).

## A round's schedule

**Performed by:** Call manager

A round plans each of the call's evaluation steps from its start: the round's
cut-off, or the start of its evaluation once that has begun. Each step starts when
the step before it is due (or together with it, when it **runs alongside the
previous step**) and is due when its duration has run out on the working calendar.

A step's due date in a round comes from the first of these that is set:

1. **The round's fixed due date** — a date set for this round. A date that falls on
   a non-working day moves to the end of the next working day.
2. **The round's duration** — a duration for this round only.
3. **The call's duration** — the step's **Estimated duration (days)** on the call's
   [workflow steps](workflow-configuration.md#per-step-settings).

A step with none of them has no deadline.

### Seeing the schedule

The **Timeline** tab of the call's **Validation** page shows a round's steps as
bars along its dates (choose the round above the chart), with the non-working days
shaded and named, and each step's due date and where it comes from. A line above
it says whether durations count working days, and in which time zone.

![A round's timeline on the working calendar](../img/round-schedule-timeline.png)

The panel's **Export** downloads the timeline as **PNG** or **SVG**, or the
whole validation as the **Validation report** PDF. The **Diagram** tab's Export
offers the same for the workflow diagram.

On the call's **Rounds** tab, expand a round and open its **Steps** tab: it lists
the same steps with their **Due in this round** date, in the organization's time
zone, and where that date comes from. Its **Due date** button opens the same
dialog as a click on the timeline.

### Changing a step in one round

Click a step on the timeline (or tab to it and press Enter) to open **Schedule of *step* in *round***, and choose
what its **Due date comes from**:

- **The call's duration** — no change for this round.
- **A duration for this round** — enter the **Duration in working days** (or in
  days, when the calendar does not count working days). It is counted from when
  the step starts; the steps after it move with it.
- **A fixed due date** — the step's deadline for every proposal of the round.

![Changing the schedule of a step in one round](../img/round-schedule-dialog.png)

Only this round changes. Proposals already at the step get the new deadline at
once, and their reminders are sent again; later steps take it into account when
they start.

### Warnings

Once a schedule is saved, the timeline and the **Steps** tab flag the dates that
need a look:

| Warning | Meaning |
|---|---|
| **Moved off a non-working day** | The fixed date fell on a day off and was moved to the end of the next working day. |
| **Due after the round's decision date** | The step ends after the round's planned decision: its allocation date, or the cut-off plus the call's target decision days. |
| **Due before the step starts** | A fixed date lies before the step can start. |
| **No duration** | The step has neither a duration nor a fixed date, so it has no deadline. |

### Moving running deadlines

Each running step records how it got its deadline: counted from a duration, the
round's due date, or set otherwise. When the working calendar changes after steps
have started, the round's **Steps** tab says that a running deadline differs from
the schedule, and **Apply the schedule** moves those steps' deadlines to the dates
the schedule now gives them. Their reminders
are sent again. Deadlines set otherwise, such as by hand, stay.

### In the dry run and the mail previews

The **Dry run** tab of the call's **Validation** page and the mail previews date
deadlines as the call would, on this calendar and from the round's schedule.

- **Dry run** counts from day 0, when evaluation starts, and shows each day's date
  beside its number. A running step's **Due** row gives its deadline day and date,
  the duration counted (working days when the calendar counts them) and where it
  comes from: the call's duration, the round's, or the round's fixed due date. A
  "deadline approaching" reminder goes out its number of calendar days before that
  date, as the real reminder does.
- **A mail's preview** names the deadline the step has in the round's schedule,
  with its **Deadline** row saying where it comes from. A step with no duration and
  no fixed date shows an example date.

Both follow the call's latest round. When the call has more than one round, pick
another under **Round schedule** to check its durations and fixed due dates.

## See also

- [Call calendar and calendar feed](call-calendar.md): the round's dates on a month
  calendar, and in your own calendar app
- [Deadline handling](workflow-configuration.md#deadline-handling): what happens
  when a deadline passes
