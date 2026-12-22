---
requires:
  - feature:user.show_notification_inbox
---

# Notifications

Waldur emails you when something happens that concerns you: an order is done,
an invoice is ready, you are invited to a project or assigned a review. Your
**Notifications** page keeps a copy of those emails, so you can read them again
even if one was lost or filtered as spam.

The page and the bell are there only if your administrator turned them on.

## Find your notifications

Click the bell at the top right of any page, including the apps. A dot on the
bell means you have notifications you haven't opened yet. You can also open
**Notifications** in your profile.

Your user dashboard shows **New notifications** with how many arrived since you
last opened the page.

## Read a notification

The list shows the newest first. Each row has:

- **Status**: **Unread** until you open it, then **Read**.
- **Kind**: what it's about, such as **Orders**, **Proposals** or
  **Invitations**.
- **Delivery**: **Sent**, **Failed**, or **Not sent** when that kind of email
  is switched off on your site.

Click a row to read the email as it was sent. Opening it marks it as read. Click
**Mark all as read** to mark the whole list at once. Use the filter button to
show only some kinds or delivery states.

Open the row's **⋮** menu to go to what the notification is about, such as the
order, project, proposal or support request.

## Links that work only from the email

Links that sign you in or accept an invitation are personal, so Waldur doesn't
keep them, and passwords aren't kept either. Where the email had one, the copy
shows **Email only**. Use the link in the email itself, or the row's **⋮** menu,
which offers the same in Waldur where there is one, for example
**View your invitations**.

## Address match { data-requires="setting:NOTIFICATIONS_MATCH_BY_ADDRESS" }

If your administrator turned on matching by address, the list also shows
emails that were sent to your email address before they were recorded for your
account. They are marked **Address match**.
