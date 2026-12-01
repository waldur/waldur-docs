# Billing and accounting in Waldur

Waldur's accounting and billing components are responsible for collecting accounting data and presenting
it to end users. It features built-in reporting and accounting functionality, enabling the tracking of
usage information for each project and its resources. During the service offering creation process,
providers can define accounting components (such as CPU-h, GPU-h, and storage for HPC; CPU, RAM, and
storage for VMs) and set the pricing plans for each component. Consumers can view usage information
according to the policies established by the provider.

From a provider point of view, Waldur supports invoice generation and exposes enough of information via APIs to
integrate with custom payment providers.

Waldur offers convenient tools for consumers to view resource usage information. The user interface displays
overall usage data within a project and breaks down monthly usage across resource components such as CPU,
GPU, and storage. End users can export this usage data in PDF, CSV, and XLSX formats. Access to information
varies by user role: project members can see details for their specific projects, while organization owners
can view information for all projects within their organization.

## Billing models

Waldur supports three billing models for resource components, configurable per offering:

- **Monthly (Limit-based)**: Resources are billed each month based on reserved limits. This is the default for OpenStack Tenant offerings. Limits can be changed at any time, with billing adjusted on the current invoice.
- **Prepaid (One-time + Pre-paid)**: Resources are billed upfront for the full subscription period, as `price × limit × months`. An end date is required. Changing a limit before the end date is charged, or credited, for the rest of the term; see [Prepaid allocations](#prepaid-allocations).
- **Usage-based**: Resources are billed on polled consumption, for example core-hours and GB-hours for OpenStack tenants. Quotas cap usage and are not billed.

These models can coexist on the same offering — for example, CPU cores can be prepaid while a management fee remains monthly. Custom components (e.g., consultancy hours) can use the "Maximum total" limit period for flat one-time charges.

A plan can also override how the offering's built-in components are billed through its **billing mode** (inherit, limit-based or usage-based), so one OpenStack offering can carry a reserved plan and a pay-as-you-go plan side by side. Prepaid is not among the plan modes: it says *when* a limit-based subscription is paid rather than how consumption is counted, so it stays on the components and is set there. Customers switch between them with a plan change: the limit fee is charged for the plan's current billing period (whole month for monthly plans, per day for daily plans) and usage accrues from the switch. See [Offering a limit-based and a usage-based plan side by side](../user-guide/service-provider-organization/adding-an-offering.md#offering-a-limit-based-and-a-usage-based-plan-side-by-side).

For configuration details, see [Configuring billing model per component](../user-guide/service-provider-organization/adding-an-offering.md#configuring-billing-model-per-component).

## Prepaid allocations

A prepaid component is priced per unit per month and paid for the whole term up front.

### Counting months

Every period is counted in **calendar months**, counted back from its end date. Each whole
month counts as one, whatever its length, and the part left at the start of the period counts as a
fraction of that month's own days. For example, 26 November 2026 to 3 July 2027 is 7 whole months
(3 December to 3 July) plus the 7 days from 26 November to 3 December, as a fraction of the
30-day month that ends there (3 November to 3 December): 7 + 7/30 = 7.23 months. A
31-day month is exactly one month and a year with 29 February exactly twelve.

The same count is used for the purchase and for a change of limits during the term. A renewal's
extension is always a whole number of months, added to the end date. Only at a month end can the
two differ: a one-month renewal from 31 January ends on 28 February and is charged one month,
while a purchase or a credit over those days counts 28/31 of a month. That difference only ever
goes against the consumer, and counting the extension as 28/31 instead would let a renewal
followed by a lower limit pay money back.

So, for a component without volume discounts, buying a small allocation and raising it the same
day costs the same as buying the large one; and, on an offering that credits lowered limits,
raising a limit and lowering it again on the same day leaves no money with either side. Lowering
it later credits fewer months than the raise charged, because fewer months are left.

### Changing a limit during the term

| Change | Charge |
|--------|--------|
| Raise | (new limit − old limit) × price × the months from the day the change applies to the end date |
| Lower, with the offering set to credit (the default) | The same, as a credit |
| Lower, with the offering set to move the end date | No credit. The value already paid for all prepaid components is spread over the lower limits, so the paid-up term lasts longer, by the day: at most by the shortest maximum renewal duration of the components (50 years if none is set). A change that also raises a limit does not move the end date, and the lowered part is not credited either |
| Renewal | The raise for the rest of the current term as above, plus the new limit × price × the extension's months. A renewal that only lowers limits gets no credit; when the offering stretches the paid-up term instead, the extension starts later, when the stretched term runs out |

A resource with no end date, or one already past it, is not charged or credited for a limit
change.

Two settings of the offering decide what happens to a lowered limit. Both are under
**Integration → Operations**, on the **Billing** tab:

- **Lowering prepaid limits** (staff only): *Credit — the difference is credited for the months
  left* (the default), or *Move the end date — the value left is spread over the lower limits*.
- **Renewal with lower prepaid limits** (the provider can set it): for a renewal that only lowers
  limits, no credit (the default), or stretch the paid-up term so the extension starts when it
  runs out. Neither refunds anything.

![The prepaid limit settings on the offering's Billing tab](img/billing/prepaid-limit-settings.png)

A limit-change order records the price quoted for its start date, or for the day it was placed,
and is quoted again when its limits or start date are edited. It is priced once more on the day
it is applied (a late approval charges only the months left then) and the order is updated to
what was charged, so the order and the invoice agree. A support ticket for the order keeps the
quote taken when the order was processed.

### Volume discounts

A component's volume discount is judged on the **whole allocation**, not on the units changed:
raising storage from 50 TB to 200 TB charges the 150 TB at the discount of a 200 TB allocation. A
credit is given back at the discount the capacity was charged at, so, on an offering that credits
lowered limits, raising into a tier and lowering again on the same day nets to nothing.

Where the discount is worked out on the organization's total across its resources, it depends on
everything else on the month's invoice. The change is then quoted without it, and the discount is
applied on the invoice.

In addition to that, Waldur offers convenient way for exporting the usage information for visualization [with
Grafana](grafana.md).

## Accounting records or invoices with VAT

Each deployment chooses how the portal presents monthly costs to organizations. This setting is global:
it applies to every organization.

- **Accounting records** (the default): costs and prices are shown without VAT, and each month is an
  accounting record. Use this when the portal tracks consumption and invoicing happens elsewhere.
- **Invoices with VAT**: costs and prices include VAT, and each month is an invoice with the issuer and
  recipient details, invoice and due dates, and a subtotal and tax breakdown.

To switch, open **Administration → User interface → Features**, select the **Organization workspace**
tab and turn on *Show costs and prices with VAT included and present monthly invoices instead of
accounting records*, then **Save**. The flag is `customer.show_invoices_with_vat`. Users see the change
the next time they load the portal.

![The invoice presentation switch in the Features list](img/billing/admin-feature-show-invoices-with-vat.png)

The switch changes the organization's **Accounting** page, the monthly record or invoice view, the
organization cost columns in the organization list, price tooltips, the offering cost chart, and the
financial growth report. The amounts stored in Waldur stay the same; only the presentation changes.

| Accounting records | Invoices with VAT |
|---|---|
| ![Organization accounting page in accounting record mode](img/billing/accounting-mode-list.png) | ![Organization accounting page in invoice mode](img/billing/billing-mode-list.png) |
| ![An accounting record, totals without VAT](img/billing/accounting-mode-detail.png) | ![An invoice with issuer details, subtotal and tax](img/billing/billing-mode-detail.png) |

In accounting record mode the totals are labelled *VAT is not included* and the print action is
**Print record**. In invoice mode, the overview of a finished month adds a VAT line, the invoice list
gains invoice date, due date, price and tax columns, and the print action is **Print invoice**.

The issuer details on an invoice come from the `WALDUR_INVOICES['ISSUER_DETAILS']` setting. On
Kubernetes, listing `billing` in the Helm chart's `waldur.features` fills them in and also turns this flag
on; see [configuration overrides](deployment/helm/docs/configuration-overrides.md).

## Invoice notifications

When an invoice is issued, Waldur emails the organization's owners a notification that carries
the invoice itself as a **PDF attachment** alongside the link to view it in the portal. The
attachment is rendered by the deployment, so the email is still sent when rendering fails: the
notification then drops the attachment and keeps the link, rather than going out without the
invoice or not at all.

The notification is `invoices.notification`, and like every other one it is off until an
administrator enables it — see [Notification management](../user-guide/staff-users/notification-management.md).
