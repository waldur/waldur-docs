# Site agent delivery health

A site agent carries out on the provider's backend what the portal decides: it pauses or
downscales an account by moving it to another QoS, and it confirms each resource whenever
the portal asks for a sync. When a message is lost, or the agent runs an old release or has
stopped, the portal still shows the resource as paused while the account keeps running
jobs on the cluster. Nothing on the resource itself tells you so.

The **Resource delivery** view lists where that has happened. It reads what agents already
report — the QoS of each account and when they last confirmed a resource — so it works
with every agent release in the field, and it never changes a resource or asks an agent
anything.

Only users with the staff or support role see the view and the warnings described here.
Through the API a personal access token additionally needs the staff or support access
scope. Everyone else gets a 403 from the endpoints and no warnings on resources.

## Opening the view

Go to **Administration → System management → Site agents** and open the **Resource
delivery** tab. Each row is a site agent offering; offerings with a problem are listed
first.

![Resource delivery tab with one offering expanded](../img/site-agent-delivery-health.png)

| Column | What it counts |
|--------|----------------|
| **Sync progress** | How many resources the agent synced lately, and how the sync is doing (see below) |
| **Not applied** | Resources whose reported QoS disagrees with their pause or downscale |
| **Not confirmed** | Resources that do not answer the syncs the portal asks for |
| **Not verifiable** | Paused or downscaled resources that cannot be checked (see below) |
| **Agents** | Each agent of the offering with its version, marked **Outdated**, **Unknown version** or **Silent** when it is |

An offering that no agent has registered for shows **No agent registered** under **Agents**.

Expand an offering to see its sync in detail and to list the resources behind its **Not applied** and **Not confirmed**
counts, oldest sync first: the resource with its backend ID, project and organization, the
problem, and when the agent last synced it. Point at the info icon beside the problem to read
the reason in words. The resource name opens the resource. Not-verifiable resources are only
counted, not listed.

Only resources in the OK or Erred state are checked.

## Sync progress

The portal asks the agents of an offering to sync each resource about once an hour, so that
whatever a lost message left undone is put right. Every 10 minutes it asks about up to 50
resources of the offering whose last sync is over an hour old.

The bar shows how many of the offering's resources were synced or created within the last
two hours. The status beside it sums it up:

- **Up to date**: every resource was synced or created within the last two hours.
- **Behind**: some resources had no sync for over two hours. Either the agent does not keep
  up, or it does not confirm those resources: after a day they are listed under **Not
  confirmed**. An offering with many hundreds of resources can also be behind because one
  round takes longer than two hours.
- **Stalled**: the agent synced none of the resources it was asked about for over two hours.
  Check that the agent runs, its log and its connection to the message queue. Where the
  offering has only a few resources, check that their accounts still exist on the backend.
  An offering whose agent has just been connected can read as stalled until its first sync.
  A stalled offering is listed among those with a problem.
- **Not served**: the portal reaches no agent of the offering that syncs resources on request,
  for example because its agents only poll. This is not a problem in itself.

Refresh the table to see the current numbers. Expand the offering for more detail:

| Field | Meaning |
|-------|---------|
| **Synced in the last hour** | A low number beside a high **Asked, not confirmed** means that the agent loses requests or is slow |
| **Asked, not confirmed** | Resources the agent was asked about and has not synced since |
| **To be asked next** | Resources whose turn has come |
| **Last request** | When the portal last asked about a resource |
| **Last sync** | When the agent last synced a resource the portal had asked about at some time |

Agents older than 1.0.8rc7 lose the requests waiting behind a slow sync, and so stay behind.
Upgrade them.

## The other tabs

- **Agent identities** — one row per registered agent, with the offering it serves (the name
  opens the offering) and its version. Expand a row for its configuration, dependencies and
  services. **Event delivery** shows the agent's event queue; an agent whose services all poll
  the API on a schedule needs none and is marked **Polling only**.
- **Agent services** — the services of every agent and their mode. Expand a service to see the
  details of the agent it belongs to, as under **Agent identities**.
- **Agent processors** — the backend processors of each service and when they last ran.
- **Agent tokens** — staff only: the tokens of the agents' service accounts.

![An agent that only polls, expanded under Agent identities](../img/site-agent-identity-polling-only.png)

## What each problem means

### Not applied on the backend

The agent reports a QoS for the account that does not match the resource:

- the resource is **paused** but the account is not on the offering's paused QoS;
- the resource is **downscaled** but the account is not on the downscaled QoS;
- the resource is **neither**, yet the account is still on the paused or downscaled QoS —
  a lifted pause that never reached the cluster.

The expected QoS names come from the offering's agent configuration (`qos_default`,
`qos_paused`, `qos_downscaled`). A QoS the provider gave an account for its own reasons is
left alone: only the paused and downscaled names count.

A change is given **one hour** before it counts. An agent in event mode applies a pause
within minutes and a polling agent on its next cycle, so a resource paused ten minutes ago
is not listed. The reason gives the date of the change, the QoS reported and expected, and
the last sync — for example: *Paused since 2026-11-18, but the site agent reports QoS
normal, expected paused (last sync 2026-12-16).*

A resource whose agent reports no QoS for its account is not checked. An erred resource is
often one whose QoS change the backend refused.

### Not confirmed by the site agent

For agents that take events, the portal asks again about a resource whose last sync is more
than an hour old, a few resources per offering at a time. A resource is
listed when it was asked after its last sync and that sync is more than **one day** old: the
agent has not confirmed this resource since. Most often its account no longer exists on the
backend; otherwise a step of the agent's sync keeps failing for it.

An offering whose agents only poll is never asked, so its count stays at 0 whatever the
backend holds.

### Not verifiable

The offering does not tell the portal which QoS to expect, so a paused or downscaled
resource cannot be checked. This is the case when the offering sets no paused or downscaled
QoS, when the agent is configured to skip QoS swaps, and when QoS enforcement is on — the
agent then pauses and downscales through job limits instead of a QoS. These resources are
counted so you know they exist, but are not reported as problems. In the last two cases a
lifted pause is not checked either.

### Agent problems

- **Outdated** — the agent runs a release older than 1.0.8rc7. Older releases in event
  mode never apply a pause whose message they missed; 1.0.8rc7 and later re-apply every
  resource's pause and downscale periodically.
- **Unknown version** — the agent did not report a version the portal can read.
- **Silent** — nothing has been heard from the agent for over an hour: none of its
  processors ran and it made no request in the modes it runs. An agent that only reports
  usage is never marked silent, as it may legitimately be quiet between reporting runs.

## Warnings on a resource

The same problems are shown on the resource page, above its details, to staff and support
only.

![Warning on a resource whose pause was not applied](../img/site-agent-delivery-resource-warning.png)

## What to do

- **Not applied** — check the agent named under **Agents**: that it runs, that it is 1.0.8rc7
  or later, and what its log says about the account. Once the agent applies the QoS and
  reports it, the resource drops off the list.
- **Not confirmed** — check whether the account still exists on the backend. If it was
  removed there, terminate the resource in the portal; if not, check the agent's log for
  errors on that account.
- **Outdated** — upgrade the agent.
- **Silent** — check that the agent's service is running and can reach the portal.

### Asking the agents again

Staff and support can ask the agents to redo their work without leaving the view:

- **Ask the agent to resync**, in the actions of a resource in the expanded list, sends that
  resource to its site agent again, as **Pull** on the resource page does. The agent then
  applies the resource's current pause or downscale and reports back.
- **Synchronize resources**, in the actions of an offering, asks its agents to reconcile every
  resource of the offering with the backend: missing accounts are recreated and user
  memberships and limits applied again. It works only when an agent of the offering takes
  these requests; otherwise the portal says so.

Both reach an agent only through its message queue, so they are offered only when an agent of
the offering processes events:

- An agent that only polls for work gets no messages. Both actions are disabled for its
  offering; the agent takes the resources up on its next scheduled run.
- **Synchronize resources** also needs an agent of version 1.0.5 or later; older agents do not
  take these requests.

Asking an agent to resync leaves the resource's state as it is. The agent does not report back
when it is done: the resource drops off the list once the agent applies its QoS and reports it.

Both only repeat what the agent should already have done, so a problem caused by the agent
itself, such as an outdated release, comes back until the agent is fixed.

### Removing an agent that no longer runs

A record of every agent that registered stays in the portal until someone removes it, so an
agent host that was retired or replaced keeps an offering marked **Outdated**,
**Unknown version** or **Silent**, and keeps the command below failing. Staff remove it
explicitly: **Remove agent** in the actions of the offering, offered for each agent the view
marks, or **Delete** under **Agent identities**.

Remove only an agent that no longer runs. Its services, processors and event queue go with
it; an agent that is still running registers again only when it restarts, and receives no
events until then.

## From the command line and the API

The same checks run from the management command, which prints one line per offering,
agent and resource with a problem, and exits with status 1 when it found any — so it can be
used in monitoring:

```bash
waldur check_site_agent_delivery
waldur check_site_agent_delivery --offering <offering UUID>
```

Through the API:

- `GET /api/marketplace-site-agent-delivery-health/` — the counts, sync progress and agents per offering;
  `offering_uuid` narrows it to one offering.
- `GET /api/marketplace-site-agent-delivery-health/resources/` — the affected resources with
  their reason, paginated; `offering_uuid` and `problem` (`flags_not_applied` or
  `never_confirmed`) narrow it.
- `GET /api/marketplace-resources/<uuid>/` — the `delivery_problems` field lists the
  resource's problems for staff and support, and is `null` for everyone else.
