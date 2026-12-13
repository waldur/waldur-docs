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

The discount is worked out on each month's invoice, from the charges on it. All charges for one
resource on the same invoice count as one allocation, at the largest it reached that month. Each
of them then gets that allocation's discount, including a charge made earlier in the month. A
charge on an earlier month's invoice keeps the discount it got.

Where the discount is worked out on the organization's total, the volume is the sum of the
allocations charged on that month's invoice, across the organization's resources. Prepaid
resources charged in an earlier month are on that month's invoice and do not count. The volume
depends on everything else on the month's invoice, so the change is quoted without the discount,
and the discount is applied on the invoice.

### Worked examples

The examples below follow one resource. Its offering has a single prepaid storage component,
priced at €2.56 per TB per month, with the volume discount formula `30 if usage >= 100 else 0`,
worked out per resource: 30% off for an allocation of 100 TB or more. The resource is bought with
50 TB, from 26 November 2026 to 3 July 2027.

Amounts are rounded as the invoice rounds them. The units charged (TB × months) are kept to ten
decimal places, and each price is then rounded **up** to the cent. A discount is rounded up to the
cent on its own, from the unrounded price.

The purchase, the raise and the later lowering below happen to the same resource, one after
the other. Each is charged, or credited, for the months left to the end date; a renewal moves the
end date out and charges the extension.

```d2
direction: right
classes: {
  source:  { style: { fill: "#e8f5e8"; font-color: "#1f2328"; stroke: "#2e7d32" } }
  derived: { style: { fill: "#fff8e1"; font-color: "#1f2328"; stroke: "#f57f17" } }
  output:  { style: { fill: "#e1f5fe"; font-color: "#1f2328"; stroke: "#0277bd" } }
}

buy: 26 Nov 2026\nbuy 50 TB\n€925.87 { class: source }
raise: 1 Dec 2026\nraise to 200 TB\n€1,899.52 { class: derived }
lower: 1 Mar 2027\nlower to 100 TB\n−€729.60 { class: derived }
end: 3 Jul 2027\nend date { class: output }
renew: Renewal\nnew limit × price\n× extension months { class: derived }

buy -> raise -> lower -> end
renew -> end: moves it out { style.stroke-dash: 3 }
```

#### Purchase

26 November 2026 to 3 July 2027 is 7 + 7/30 = 7.2333 months (see [Counting months](#counting-months)).

| Line | Calculation | Amount |
|------|-------------|-------:|
| Storage | 50 TB × 7.2333 months = 361.6666666667 TB-months × €2.56 | €925.87 |

50 TB is below the 100 TB tier, so there is no discount.

#### Raising the limit

On 1 December 2026 the limit is raised from 50 TB to 200 TB. Counted back from 3 July, there are
7 whole months to 3 December, plus the 2 days from 1 to 3 December, out of the 30-day month from
3 November to 3 December: 7 + 2/30 = 7.0667 months.

| Line | Calculation | Amount |
|------|-------------|-------:|
| Raise | 150 TB × 7.0667 months = 1,060 TB-months × €2.56 | €2,713.60 |
| Volume discount | 30%: the tier of the 200 TB allocation, not of the 150 TB added | −€814.08 |
| **Total** | | **€1,899.52** |

If the same order is approved on 15 December instead, it is priced again on that day, for the
months left then: 6 whole months back to 3 January, plus 19 days out of the 31-day month from
3 December to 3 January, which makes 6.6129 months. That is 991.9354838710 TB-months, so
€2,539.36, less €761.81 of discount: €1,777.55. The order is updated to that amount, so it
matches the invoice.

#### Raising and lowering on the same day

Lowering the limit from 200 TB back to 50 TB, also on 1 December, credits the same 1,060
TB-months: −€2,713.60. The €814.08 discount is given back with it, so the net credit is
−€1,899.52, and nothing is left with either side.

#### Lowering later, with a credit

This is the default: the offering credits a lowered limit. On 1 March 2027 the limit is lowered
from 200 TB to 100 TB. Counted back from 3 July, that leaves 4 whole months to 3 March, plus 2 days
out of the 28-day month from 3 February to 3 March: 4.0714 months.

| Line | Calculation | Amount |
|------|-------------|-------:|
| Credit | 100 TB × 4.0714 months = 407.1428571429 TB-months × €2.56 | −€1,042.29 |
| Volume discount given back | 30%, the percent the capacity was charged at | €312.69 |
| **Total** | | **−€729.60** |

The credit is for 4.07 months, against the 7.07 months the raise was charged for, because only
4.07 months are left.

#### Lowering later, with the end date moved

This applies when staff have set **Lowering prepaid limits** to *Move the end date*. The same
change on 1 March 2027, from 200 TB to 100 TB, gives no credit and no charge. Instead, the 124
days left (1 March to 3 July) are re-spread at the lower limits:

- Value paid per month: 200 TB × €2.56 = €512.00. Cost per month at the new limit: 100 TB ×
  €2.56 = €256.00.
- 124 days × 512 / 256 = 248 days from 1 March, rounded up to a whole day.
- The end date moves out by 124 days, from 3 July to **4 November 2027**.

Other cases on the same date:

| Change | Days from 1 March | New end date |
|--------|-------------------|--------------|
| 200 TB → 150 TB | 124 × 512 / 384 = 165.33, rounded up to 166 | 14 August 2027 |
| 200 TB → 100 TB, plus an unchanged component worth €200.00 a month | 124 × (512 + 200) / (256 + 200) = 193.61, rounded up to 194 | 11 September 2027 |
| 200 TB → 10 TB, with the component's maximum renewal duration set to 3 months | 124 × 512 / 25.6 = 2,480; capped at 3 months after 3 July | 3 October 2027 |

The unchanged component lowers the stretch, because the resource has a single end date and that
component's value is spread too. A change that also raises any limit does not move the end date,
and the lowered part is not credited either.

#### Renewal with a raise

On 1 December 2026, the resource is renewed for 12 months and raised from 50 TB to 200 TB in the
same order:

| Line | Calculation | Amount |
|------|-------------|-------:|
| Rest of the current term, until 3 July 2027 | 150 TB × 7.0667 months × €2.56 | €2,713.60 |
| Volume discount | 30%, the tier of the 200 TB allocation | −€814.08 |
| Extension, 3 July 2027 to 3 July 2028 | 200 TB × 12 months × €2.56 | €6,144.00 |
| Volume discount | 30% | −€1,843.20 |
| **Total** | | **€6,200.32** |

With a one-month extension instead, the extension line is 200 TB × 1 month × €2.56 = €512.00, less
€153.60 of discount, so the renewal comes to €2,257.92.

#### Renewal that only lowers limits

On 1 March 2027, the resource is renewed for 12 months at 100 TB, down from 200 TB:

- With the default setting, the current term is not credited. The extension runs from 3 July 2027
  to 3 July 2028: 100 TB × 12 months × €2.56 = €3,072.00, less €921.60 of discount, which comes to
  **€2,150.40**.
- With **Renewal with lower prepaid limits** set to stretch the paid-up term, the paid-up term
  moves to 4 November 2027, as in the example above. The extension then runs from 4 November 2027
  to 4 November 2028, at the same €2,150.40.

#### Volume discounts in more detail

The same component and formula as above (30% off for an allocation of 100 TB or more, worked out
per resource), with the term ending on 3 July 2027.

**Buying big, or buying small and raising on the same day.** These cost the same. On 1 December
2026 (7.0667 months to the end date):

| Purchase | Charges on the December invoice | Discount | Total |
|----------|---------------------------------|---------:|------:|
| 200 TB | 200 TB × 7.0667 × €2.56 = €3,618.14 | −€1,085.44 | €2,532.70 |
| 50 TB, raised to 200 TB the same day | €904.54 for the purchase + €2,713.60 for the raise | −€271.36 − €814.08 | €2,532.70 |

The 50 TB purchase gets 30% too, because both charges are on one invoice and the resource's
allocation that month is 200 TB.

**Raising in a later month.** The resource is bought with 50 TB on 26 November 2026. It costs
€925.87, with no discount, on the November invoice. On 1 December the limit is raised to 200 TB,
which costs €2,713.60 less €814.08, so €1,899.52. The November charge keeps its 0%, so the two
come to €2,825.39.

**Raising later in the same month.** The resource is bought with 50 TB on 1 December 2026, for
€904.54. On 10 December the limit is raised to 200 TB. That is 6 + 24/31 = 6.7742 months:
150 TB × 6.7742 = 1,016.1290322581 TB-months, which is €2,601.30 less €780.39, quoted as €1,820.91.
On the invoice the purchase also gets 30%, −€271.36, so December comes to €2,454.09.

**Lowering below the tier.** The resource is bought with 200 TB on 26 November 2026, for
€3,703.47 less €1,111.05 (30%), so €2,592.42. On 1 March 2027 the limit is lowered to 50 TB, below the
100 TB tier. The 150 TB taken off is credited for 4.0714 months, at the 30% it was charged at:
−€1,563.43 + €469.03 = −€1,094.40. The 50 TB that is kept was paid for at the 30% price, and
nothing is charged back for it.

**Graduated tiers.** With the formula `30 if usage >= 100 else (10 if usage >= 50 else 0)`:

| Date | Change | Charge | Discount | Total |
|------|--------|-------:|---------:|------:|
| 26 Nov 2026 | Buy 60 TB (7.2333 months) | €1,111.04 | 10%: −€111.11 | €999.93 |
| 1 Dec 2026 | Raise to 200 TB: 140 TB × 7.0667 months | €2,532.70 | 30%: −€759.81 | €1,772.89 |
| 1 Mar 2027 | Lower to 80 TB: 120 TB × 4.0714 months | −€1,250.75 | 30%: +€375.23 | −€875.52 |

The purchase keeps its 10%, because it is on an earlier month's invoice. The credit is given back
at the 30% of the latest charge, even though 80 TB is in the 10% tier.

**Discount on the organization's total.** Here the plan component's discount is worked out on
the organization's total rather than per resource, with the same formula:

| What is charged in December 2026 | Volume on the December invoice | Discount |
|----------------------------------|-------------------------------:|---------:|
| Two new resources of 60 TB each, both bought in December | 60 + 60 = 120 TB | 30% on both: each €1,085.44 − €325.64 = €759.80 |
| One new 60 TB resource; the organization's other 60 TB resource was bought in November | 60 TB | none |
| As above, and the November resource is raised from 60 TB to 80 TB in December | 60 + 80 = 140 TB | 30% on the raise (€361.82 − €108.55) and on the new resource (−€325.64) |

In the last case the raise is quoted at €361.82, gross, with a note that the discount is applied
on the invoice.

#### At a month end

A one-month renewal of a 50 TB term ending on 31 January 2027 runs to 28 February and is charged
for one month: 50 TB × €2.56 = €128.00. A purchase, or a credit, over the same days counts
28/31 = 0.9032 months, which comes to €115.62.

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
