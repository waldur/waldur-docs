# Site agents

## What a site agent does

A site agent is a service that runs next to a provider's own system, such as a SLURM cluster, a Kubernetes platform or an identity service, and connects it to a Waldur [offering](marketplace.md). It turns marketplace orders into backend operations, keeps project teams in step with the backend's accounts, and reports usage back for [billing](billing.md). The agent only opens outbound connections to the Waldur API, so Waldur never needs network access to the provider's site.

## How an agent fits in

An agent runs in one or more modes. `order_process`, `report` and `membership_sync` poll the Waldur REST API on a schedule; `event_process` subscribes to Waldur's event stream over STOMP and acts as soon as something changes. A backend plugin translates each operation into the backend's own commands or API calls.

```d2
direction: right
classes: {
  source:  { style: { fill: "#e8f5e8"; font-color: "#1f2328"; stroke: "#2e7d32" } }
  derived: { style: { fill: "#fff8e1"; font-color: "#1f2328"; stroke: "#f57f17" } }
  output:  { style: { fill: "#e1f5fe"; font-color: "#1f2328"; stroke: "#0277bd" } }
}

waldur: Waldur {
  class: output
  api: REST API { class: output }
  stomp: Event stream\n(STOMP over WebSocket) { class: output }
}

agent: Site agent {
  class: derived
  orders: order_process { class: derived }
  report: report { class: derived }
  members: membership_sync { class: derived }
  events: event_process { class: derived }
}

backend: Backend system\n(SLURM, MOAB, Rancher, ...) { class: source }

agent.orders -> waldur.api: fetch orders
agent.report -> waldur.api: submit usage
agent.members -> waldur.api: fetch teams
agent.events -> waldur.stomp: subscribe
agent -> backend: plugin: CLI or API
```

Arrows show who opens the connection: always the agent.

## An order, end to end

When a user orders a resource from an agent-backed offering, Waldur only records the order; the agent does the work. It finds the order by polling for orders that are pending provider or executing, or by fetching the order an event names. It approves an order that waits for the provider, creates the resource through the backend plugin, writes the backend's identifier onto the Waldur resource and marks the order done, which sets the resource to OK. If the backend fails, the agent marks the order erred instead.

```d2
shape: sequence_diagram
classes: {
  source:  { style: { fill: "#e8f5e8"; font-color: "#1f2328"; stroke: "#2e7d32" } }
  derived: { style: { fill: "#fff8e1"; font-color: "#1f2328"; stroke: "#f57f17" } }
  output:  { style: { fill: "#e1f5fe"; font-color: "#1f2328"; stroke: "#0277bd" } }
}

user: User { class: source }
waldur: Waldur { class: output }
agent: Site agent { class: derived }
backend: Backend { class: source }

user -> waldur: order a resource
waldur -> waldur: order pending provider,\nresource Creating
agent -> waldur: list orders (polling)\nor get order (event)
agent -> waldur: approve by provider
waldur -> waldur: order executing
agent -> backend: create the resource
backend -> agent: backend ID
agent -> waldur: set resource backend ID
agent -> waldur: set order state done
waldur -> waldur: order done,\nresource OK
```

An order that is already executing, for example because the offering approves orders automatically, skips the approval step. Update and termination orders follow the same path.

## Usage to invoice

In `report` mode the agent reads usage from the backend's accounting, for example SLURM's job accounting, and submits it per resource and component as a running total per month (by default for the current and the previous month, so late accounting is still picked up). Waldur stores it as component usage; for components billed by usage, each report creates or updates the resource's invoice item for the month.

```d2
direction: right
classes: {
  source:  { style: { fill: "#e8f5e8"; font-color: "#1f2328"; stroke: "#2e7d32" } }
  derived: { style: { fill: "#fff8e1"; font-color: "#1f2328"; stroke: "#f57f17" } }
  output:  { style: { fill: "#e1f5fe"; font-color: "#1f2328"; stroke: "#0277bd" } }
}

backend: Backend accounting { class: source }
agent: Site agent\n(report) { class: derived }
usage: Component usage\n(per resource, per month) { class: derived }
plan: Plan price\n(usage component) { class: source }
item: Invoice item\n(price × usage) { class: output }
invoice: Monthly invoice { class: output }

backend -> agent: usage per component
agent -> usage: set usage
usage -> item: quantity
plan -> item: unit price
item -> invoice: appended
```

Usage reported for a limit-based component is recorded and shown, but the invoice charges the limit; see [What a price can depend on](billing.md#what-a-price-can-depend-on).

## Learn more

- [Site agent](../../admin-guide/providers/site-agent/index.md) — installation, configuration and the [list of plugins](../../admin-guide/providers/site-agent/index.md#plugins).
- [Plugin architecture](../../admin-guide/providers/site-agent/docs/architecture.md) — agent modes, event processing and reconciliation in depth.
- [Plugin development guide](../../admin-guide/providers/site-agent/docs/plugin-development-guide.md) — writing a plugin for a new backend.

## Related concepts

- [Marketplace](marketplace.md) — offerings, plans and components an agent serves.
- [Lifecycle](lifecycle.md) — the order and resource states the agent moves through.
- [Billing](billing.md) — how reported usage becomes an invoice.
