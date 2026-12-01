---
requires:
  - setting:MATRIX_ENABLED
  - feature:project.show_matrix_chat
---

# Chat notifications

Waldur lets you know about new chat messages in three ways:

- in Waldur itself, while you have it open: a pop-up when someone mentions
  you (in a room set to **All messages**, also for every new message and when
  someone starts a call), and the number of unread messages in the browser
  tab's title;
- desktop notifications from your browser, while Waldur is open in a
  background tab or a minimised window;
- email, for mentions you have not read within an hour. Chat email is off
  until you turn it on.

## Room notification levels

Each room has its own level. In the chat drawer, open the room's ⋮ menu,
choose **Notifications**, and pick one:

- **All messages**: every new message in the room, and when someone starts a
  call.
- **Mentions only**: when someone mentions you or replies to you, or a room
  admin notifies everyone in the room.
- **Mute**: nothing from this room. A muted room never shows a pop-up or a
  desktop notification, and never appears in chat email.

Room admins notify everyone by typing **@room**. The mention list also offers
it when you type **@everyone**, **@channel** or **@here**; all of them reach
everyone in the room, online or not.

A room you haven't set on its own follows **All rooms** in
[Notification settings](#notification-settings), which starts at **Mentions
only**. **All rooms** can't be set to **Mute**; to silence every room for a
while, [pause](#pausing) instead. Room levels belong to your account, so they
apply in every browser.

In the room list, a room set differently from **All rooms** shows a bell
beside its name: a ringing bell for **All messages**, a plain bell for
**Mentions only**. A muted room always shows a crossed-out bell.

The room level decides what pops up and what your browser notifies you about.
Chat email has its own level (see [Chat email](#chat-email)): apart from
**Mute**, the room level does not change it.

## Notification settings

All chat notification settings are in one dialog. To open it, click the bell
beside the conversation filter at the top of the room list, or open a room's ⋮
menu and choose **Notifications → Notification settings**. The **Notification
settings** link at the bottom of every chat email opens it too.

- **Pause**: pauses chat email, pop-ups and desktop notifications together
  (see [Pausing](#pausing)).
- **Desktop notifications** (this browser): turn them on, and choose whether
  they show the message text.
- **Email** (your account): when to email you (see [Chat email](#chat-email)).
- **Rooms** (your account): **All rooms**, the level every room follows unless
  you set it on its own, and each room's level. With six or more rooms there
  is a search box. Until you are a member of a chat room, it says **No
  conversations yet**: levels can be set once you are.

**Pause** and **Email** show only once you have a chat account.

## Pop-ups in Waldur

While Waldur is open, a pop-up shows a one-line preview of the message; for an
attachment it says **sent a file**. Previews are hidden while you share your
screen in a call, so a message does not appear in front of the people watching.

## Desktop notifications

Your browser can show a desktop notification when someone mentions you, or
writes or starts a call in a room set to **All messages**, while Waldur is in
the background:
open, but only in background tabs or minimised windows. A Waldur window that
is still on screen counts as in view, even while you work in another window.
With every Waldur tab closed, there are no desktop notifications; chat email
covers that case.

### Turning them on

Waldur does not ask your browser for permission on its own. After you send
your first message, or after a mention arrives while Waldur is in the
background, the chat drawer shows **Don't miss replies**. Click **Turn on**,
then allow notifications when your browser asks. Dismiss the notice to stop
it from showing again.

You can also turn them on at any time:

1. Open [Notification settings](#notification-settings).
2. Under **Desktop notifications**, click **Turn on**, then allow
   notifications when your browser asks.

The dialog says **Desktop notifications are on in this browser.** once they
are on. Notifications are allowed per browser, so turn them on in each browser
you use. If it says **This browser cannot show desktop notifications.**, your
browser cannot show them, as with Safari on an iPhone or iPad, or a Firefox
private window.

### If your browser blocks them

If you blocked notifications for Waldur earlier, Waldur cannot ask again: only
the browser's site settings can allow them. The notice and the dialog then say
where:

- Chrome, Edge and other Chromium-based browsers: click the icon at the start
  of the address bar and open **Site settings**.
- Firefox: click the permissions icon in the address bar.
- Safari on a Mac: open **Safari Settings**, then **Websites**, then
  **Notifications**.

### What a notification shows

A desktop notification names the sender and the project, for example **Alice
Smith mentioned you**, but not what they wrote. When several mentions or
messages are waiting in one room, the title gives only their number, such as
**3 mentions** or **3 new messages**, without a name. A call start reads
**Alice Smith started a call**, in a pop-up too; it has no message text to
show.

To include the message text, turn on **Show message text in desktop
notifications** under **Desktop notifications** in
[Notification settings](#notification-settings). It is off by default and
applies only to you, in this browser: someone else signing in on the same
browser has their own setting.

Message text is never shown while you share your screen in a call. When you
start sharing, Waldur also closes the notifications that show text.

You get one notification per room, even with Waldur open in several tabs: a
later message in the same room replaces it. Clicking it opens the room in
Waldur. It closes by itself when you read the room, when the message is
deleted, or when you mute the room.

## Chat email

Chat email is for the times you are not in Waldur. It is off until you turn it
on.

### Choosing what to get

Open [Notification settings](#notification-settings); the **Notification
settings** link at the bottom of every chat email leads there too. Under
**Email**, in **When to email me**, choose:

- **Off**, the default: no chat email.
- **Mentions**: when someone mentions you or adds you to a project chat, and
  you haven't read it within an hour.
- **Mentions and a daily summary**: mentions, and each morning the other
  messages you haven't read.
  Every chat email you get at this level also lists the rooms with other
  unread messages.

How chat email is sent:

- **One email at a time.** A single email lists everything waiting for you,
  across all your project chats, and you get at most one chat email every 4
  hours. A mention that becomes due sooner waits for the 4 hours to pass, and
  is left out if you read it meanwhile.
- **What counts as a mention.** A reply to you counts, and so does a room
  admin notifying everyone in the room. A mention is emailed once it has been
  unread for an hour, together with anything else waiting at that point, and
  never twice.
- **New chats.** When you are added to a project chat, the next email says so,
  unless you have opened Waldur since you were added.
- **Unread messages with a daily summary.** Every chat email at this level, whatever
  caused it, also lists the rooms with unread messages that no earlier chat
  email listed. Unread messages alone cause an email only once a day, from
  08:00 UTC unless your administrator chose another hour: the morning email. Nothing unread means no morning email.
- **Only from now on.** Turning chat email on does not email you about
  mentions from before you turned it on, and your first email at
  **Mentions and a daily summary** lists only unread messages from after you
  chose it.
- **Muted rooms** never appear in chat email.
- **Project chats only.** Discussions of workflow steps and calls never appear
  in chat email.
- **Deleted messages.** A message deleted before the email goes out is never
  emailed.

Each room in the email shows the project and its organization, how many
messages are unread, up to three of the people who wrote them, how many
mention you, and a link that opens the room's chat in Waldur. Messages are
end-to-end encrypted, so the email cannot show what anyone wrote. It contains
no tracking images or tracked links.

If the **Email** section says **Chat email isn't available**, the operator
of your Waldur has not switched chat email on, and you cannot choose a level.
Pausing still works.

If **Notification settings** shows only **Rooms**, the operator has switched
chat notifications off: Waldur then shows no pop-ups or desktop notifications
and sends no chat email.

### Pausing

Under **Pause** in [Notification settings](#notification-settings), choose
**1 hour**, **Until tomorrow morning** (08:00 tomorrow,
in your computer's time zone) or **1 week**. A pause lasts at most 7 days.

While paused, you get no chat email, and Waldur shows no chat pop-ups or
desktop notifications. The unread count in the browser tab's title still
updates. The dialog shows **Paused until** and the end time, and the bell
beside the conversation filter is crossed out; click **Resume** to end the
pause early.

Mentions wait while you are paused. When the pause ends, the mentions you
still have not read, and the chats you were added to meanwhile, go out in your
next chat email, under the usual rules.

### Unsubscribing

Every chat email ends with an **Unsubscribe from chat email** link. It opens a
page in Waldur with a **Turn off chat email** button, which works without
signing in. Opening the link changes nothing until you click the button. The
page then says **Chat email is off for the address this mail went to.** and
your level is **Off**.

A link stops working after 60 days, and as soon as you change your chat email
level after that mail was sent. The page then says **This link has expired or
isn't valid.**; turn chat email off in
[Notification settings](#notification-settings) instead.

Your mail app may also offer its own unsubscribe button for chat email; it
does the same. Either way, only chat email is turned off, not the other email
Waldur sends you. To get chat email again, choose a level under **Email** in
[Notification settings](#notification-settings).
