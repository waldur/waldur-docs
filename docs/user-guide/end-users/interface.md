# Interface introduction

This page is a tour of the Waldur interface: what each part of the screen is for, and where to
find the things you will use most often.

## The main screen

After signing in you land on your **user dashboard** — a summary of your profile, the resources
you can reach and the roles you hold.

![User dashboard](../img/interface-user-dashboard.png)

Three areas make up every page:

- **Sidebar** (left) — your main working tool. **Organizations** and **Projects** list the ones
  you belong to, **Resources** filters everything you have access to, and **Reporting**,
  **Marketplace**, **Support** and **Administration** appear according to your role.
  **Add resource** at the top starts an order.
- **Top bar** — [search](#search) (`⌘K` or `Ctrl+K`), the support drawer, pending tasks, and
  your user menu.
- **Workspace** — the page content itself, with its own menu of tabs just underneath the title.

## Organization and project workspaces

Selecting an organization or a project switches the workspace to it. The tabs under the name are
scoped to that object — for an organization: its dashboard, projects, resources, team, accounting
and policies.

![Organization workspace](../img/interface-organization-workspace.png)

!!! note
    Which tabs you see depends on your role. Organization-level tabs are only available if you
    hold a role in that organization; a project member sees the project workspace instead.

## Search

The search in the top bar finds what you can already open elsewhere in Waldur, by part of its
name:

- **Organizations**, **projects** and **resources**.
- **Proposals**, by name or by ID: `202611-010` finds `NATIONAL-R-EUROHPC-RE-202611-010`.
- **Calls**, by name, by ID or by the ID of one of their rounds.
- **Reviews**, by the proposal's name or ID. You can also find a review by its reviewer's name,
  from three letters on, but only where the review shows you who wrote it. Applicants see
  reviewers' names only on calls that show reviewers to applicants. Other readers outside the
  call's team do not see who wrote a blind review.

Results are grouped, one tab per kind, and the search opens on the first group that found
something. Where calls are the main use of the portal, proposals, calls and reviews come first.
A result opens the page that fits your role: a call manager reaches a proposal from the call's
management, while an applicant reaches it from their own proposals.

## User menu

Click your name in the top-right corner to open the user menu.

![User menu](../img/interface-user-menu.png)

| Entry | What it is for |
|-------|----------------|
| **User dashboard** | Your profile, resources and roles |
| **Credentials** | Password and SSH keys |
| **Resource requests** | Resources you have requested |
| **My proposals** | Proposals you have submitted to calls |
| **Permission requests** | Requests to join an organization or project |
| **Audit logs** | A record of your own actions |
| **Language**, **Dark theme** | Interface language and colour mode |
| **API token** | Your token for the REST API, with a copy button |

### Personal access tokens in the user menu { data-mentions="setting:PAT_ENABLED" }

If your account is allowed personal access tokens, **Credentials** also holds them: scoped,
time-limited tokens for scripts and integrations. See
[Personal access tokens](personal-access-tokens.md).

## Getting help

The speech-bubble icon in the top bar opens the **Support** drawer: your requests, their status,
and a **Create** button for raising a new one — without leaving the page you are on.

![Support drawer](../img/interface-support-drawer.png)

The bell icon beside it opens **Pending tasks**, listing the confirmations waiting on you — orders
to approve, invitations to accept, requests to review. It is empty when there is nothing to act on.
