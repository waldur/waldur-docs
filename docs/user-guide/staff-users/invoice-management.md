# Invoices (staff)

Staff and support users can see the invoices of every organization in one place, and staff decide
how invoices reach the organizations: sent by hand, or emailed automatically once they are
finalized at month end.

## Listing all invoices

Open **Support → Customer support → Invoices**. The **Invoices** tab lists every organization's
invoices, newest period first.

![All invoices across organizations](../img/support-invoices-list.png)

Each row shows the invoice number, the organization, the billing period, the state, the invoice and
due dates, and the price, tax and total. The invoice number opens the invoice; the organization
name opens that organization's billing page.

- **Filter** by organization and state with the filter button, or click a value in the
  **State** column to filter by it.
- **Export** the list, with the filters applied, as CSV, Excel or PDF.
- The row menu offers **Send notification** and **Mark as paid**. Both are available to staff
  only, so support users see no menu.

The **Invoice items** tab lists the individual charges on the invoices (one per resource and
component), filtered by organization, period, project and offering. Usage for many resources can
be imported from there with **Import usage**.

![Invoice items of all organizations](../img/support-invoice-items.png)

!!! note
    Unless the deployment shows invoices with VAT (the `customer.show_invoices_with_vat` feature),
    monthly invoices are presented as accounting records: the tab and its columns are then called
    **Accounting records** and **Record number**.

## Sending invoices to organizations

An invoice is emailed to the organization's **invoice recipients**: the addresses in its
**Invoice emails** field, or the organization owners when that field is empty (see
[Invoice recipients](organization-management.md#invoice-recipients)). The email links to the
invoice and attaches it as a PDF.

### Sending an invoice by hand

Choose **Send notification** in the invoice's row menu. Only a finalized invoice (state
**Created**) can be sent. Sending again sends it again.

![Sending an invoice by hand](../img/support-invoice-send-notification.png)

### Sending invoices automatically

To email every invoice once it is finalized, enable **Send invoices on finalization**
(`SEND_INVOICES_ON_FINALIZATION`) under **Administration → Marketplace → Settings →
Notifications**.

![The setting that sends invoices automatically](../img/invoice-sending-setting.png)

With the setting on:

- Each invoice is sent once, right after month-end finalization. With a finalization grace
  period, that is when the grace period ends.
- A send that fails, for example because the mail server is unreachable, is retried hourly for
  seven days after finalization. An invoice is recorded as sent only once the mail server has
  accepted it for at least one recipient.
- Invoices finalized before the setting was turned on, more than seven days earlier, are not sent.
  Switching it on does not email old invoices.
- An invoice that cannot be finalized does not hold back the others.

These invoices are not sent:

- invoices with a zero total;
- invoices of archived organizations;
- invoices of organizations with an active fixed-price payment profile;
- invoices of organizations whose accounting started after the invoice's month, when accounting
  start dates are enabled;
- invoices of organizations with no invoice recipients.

When the setting is on, every organization's contact information shows the **Invoice emails**
field, so owners can see and change where their invoices go.

!!! warning
    All notifications are disabled by default, and invoice emails are only sent while the
    `invoices.notification` notification is enabled. Enable it under **Support → User
    management → Notifications** (see [Notification management](notification-management.md)) or in
    the `waldur.notifications` list of the Helm chart. Enable `invoices.invoice_emails_changed` with
    it, so owners are told when the invoice recipients change.

!!! note
    Deployments can also turn automatic sending on with the `send_customer_invoices` feature of the
    Helm chart (`WALDUR_INVOICES["SEND_CUSTOMER_INVOICES"]`). Either one enables it.
