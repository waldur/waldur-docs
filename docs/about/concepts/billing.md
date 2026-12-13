# Billing & invoicing

## Overview

Waldur tracks the consumption of every [marketplace](marketplace.md) resource and turns it into invoice items, which roll up into monthly invoices per [organization](platform.md). Operators decide pricing in the offering's [plan](marketplace.md); consumers see what they will be charged before they order. Credits, compensations, and prepaid charges are first-class — they are extra invoice items, not a separate billing pipeline.

## How a charge flows

```d2
direction: down
classes: {
  source:  { style: { fill: "#e8f5e8"; font-color: "#1f2328"; stroke: "#2e7d32" } }
  derived: { style: { fill: "#fff8e1"; font-color: "#1f2328"; stroke: "#f57f17" } }
  output:  { style: { fill: "#e1f5fe"; font-color: "#1f2328"; stroke: "#0277bd" } }
}

plan: Plan\n(price per unit) { class: source }
component: Component\n(metered unit) { class: source }
usage: Component usage\n(reported by plugin) { class: source }

item: Invoice item\n(price × usage × period) { class: derived }
credit: Credit\n(prepaid balance) { class: derived }
compensation: Compensation\n(adjustment) { class: derived }

invoice: Monthly invoice { class: output }
org: Organization { class: output; shape: person }

plan -> item: rate
component -> usage: meters
usage -> item: quantity
item -> invoice: appended
credit -> invoice: offset
compensation -> invoice: offset
invoice -> org: billed
```

## Key concepts

| Concept | One-liner | Reference |
|---|---|---|
| Invoice item | A single line on an invoice — one resource, one component, one period. | [Glossary](../terminology/glossary.md) |
| Invoice | A monthly statement aggregating all invoice items for one organization. | [Admin guide](../../admin-guide/billing-and-accounting.md) |
| Billing model | How an offering charges: monthly (limit-based), usage-based or prepaid (one-time + recurring). A plan may override it for the built-in components. | [Admin guide](../../admin-guide/billing-and-accounting.md#billing-models) |
| Period | The window an invoice item covers — month, quarter, year, or total. | [Glossary](../terminology/glossary.md) |
| Credit | A prepaid balance attached to an organization or project that offsets future invoice items. | [User guide](../../user-guide/customer-organization/credit-management.md) |
| Compensation | An ad-hoc adjustment (refund, discount) applied to an invoice. | — |

## Billing models

Two models cover almost every offering and can be mixed within a single offering:

- **Monthly (limit-based)** — billed each month based on reserved limits; limits can change anytime and the current invoice is adjusted accordingly. Default for OpenStack tenants.
- **Prepaid (one-time + recurring)** — billed upfront for the full subscription period (`price × limit × months`). An end date is required; mid-period limit changes create supplementary charges for the remaining time.

- **Usage-based** — billed on polled consumption (core-hours, GB-hours). Quotas cap usage and are not billed.

A "Maximum total" limit period exists for flat one-time charges (consultancy hours, setup fees).

A plan's **billing mode** (inherit, limit-based or usage-based) overrides how the built-in components are billed under that plan, so one offering can sell a reserved plan and a pay-as-you-go plan at once.

## What a price can depend on

Each component of an offering has a billing type, and the type decides where the quantity on its invoice item comes from. The plan sets the unit price, per month, quarter, half month, day, hour or quantity. A plan's billing mode can switch the built-in components to limit-based or usage-based billing; custom components keep their own type.

```d2
direction: right
classes: {
  source:  { style: { fill: "#e8f5e8"; font-color: "#1f2328"; stroke: "#2e7d32" } }
  derived: { style: { fill: "#fff8e1"; font-color: "#1f2328"; stroke: "#f57f17" } }
  output:  { style: { fill: "#e1f5fe"; font-color: "#1f2328"; stroke: "#0277bd" } }
}

mode: Plan billing mode { class: source }

fixed: Fixed { class: source }
limit: Limit { class: source }
usage: Usage { class: source }
one: One-time { class: source }
switch: On plan switch { class: source }

q_fixed: Plan amount,\nevery billing period { class: derived }
q_limit: Limit the user chose,\nper month, quarter,\nyear or in total { class: derived }
q_usage: Usage the provider\nreported { class: derived }
q_one: Plan amount,\nonce on activation { class: derived }
q_switch: Plan amount,\nonce per plan change { class: derived }

item: Invoice item\n(unit price × quantity) { class: output }

mode -> limit: limit mode { style.stroke-dash: 3 }
mode -> usage: usage mode { style.stroke-dash: 3 }

fixed -> q_fixed -> item
limit -> q_limit -> item
usage -> q_usage -> item
one -> q_one -> item
switch -> q_switch -> item
```

A prepaid one-time component is charged its limit × the months to the end date, up front. Usage reported for a limit-based component is recorded but not invoiced.

## A limit change within a month

A limit-based component has one invoice item per billing period. When the limit changes, the item is split into limit periods and each period's limit is weighted by its days, so the month is prorated per day. A raise applies from the start of the day of the change; a lower limit applies from the next day.

```d2
direction: right
classes: {
  source:  { style: { fill: "#e8f5e8"; font-color: "#1f2328"; stroke: "#2e7d32" } }
  derived: { style: { fill: "#fff8e1"; font-color: "#1f2328"; stroke: "#f57f17" } }
  output:  { style: { fill: "#e1f5fe"; font-color: "#1f2328"; stroke: "#0277bd" } }
}

before: 1–10 June\n10 cores × 10 days { class: derived }
change: 11 June\nlimit raised to 20 { class: source }
after: 11–30 June\n20 cores × 20 days { class: derived }
item: One invoice item for June\n(10 × 10 + 20 × 20) / 30\n= 16.67 cores × monthly price { class: output }

before -> change -> after
before -> item
after -> item
```

On a plan priced per day, the same item is charged 10 × 10 + 20 × 20 = 500 core-days instead.

## Lifecycle

1. Provider creates an offering with components and a plan.
2. Consumer orders a resource — see [Lifecycle](lifecycle.md).
3. Plugin reports component usage on a schedule.
4. Waldur creates or updates invoice items for the current period.
5. At month end the invoice is closed; credits and compensations are applied.
6. Operator exports the invoice (PDF/CSV/XLSX) or integrates with a payment provider via the API.

## Related concepts

- [Marketplace](marketplace.md) — where pricing is defined.
- [Lifecycle](lifecycle.md) — what state changes trigger billing events.
- [Policies](policies.md) — cap spend before the invoice is closed.
- [Platform](platform.md) — who gets billed.
