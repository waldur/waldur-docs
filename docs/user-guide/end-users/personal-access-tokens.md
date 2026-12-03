---
mentions:
  - setting:PAT_ENABLED
---

# Personal access tokens

Personal access tokens (PATs) provide a secure way to authenticate with the Waldur API for programmatic access. Unlike session-based authentication, PATs are scoped, time-limited, and can be revoked independently.

## Prerequisites

- Your account must be active.
- Your account must be allowed personal access tokens. That is the case when either:
    - staff have turned them on for every user (`PAT_ENABLED`, under **Administration > Configuration > Personal access tokens**), or
    - while they are not on for every user, staff have turned on the **Personal access tokens** option on your account, when editing the user.

Staff accounts follow the same rule. If **Personal access tokens** is missing under **Profile > Credentials**, your account is not allowed them: ask your administrator.

When an account stops being allowed tokens (staff turn `PAT_ENABLED` off and the account does not have the option), its existing tokens stop working but are not deleted. They work again if the account is allowed tokens before they expire.

## Creating a token

1. Navigate to **Profile > Credentials > Personal access tokens** and click **Create token**.

    ![PAT list](../img/pat-list-with-token.png)

2. A wizard opens. Its first step, **Purpose**, is shown only when a token template is available
   to you, such as **Site agent** for the managers of a site agent offering (see
   [Configure a site agent from Waldur](../service-provider-organization/site-agent-configuration.md)).
   A template gives the token exactly the permissions its integration needs. Pick **Custom** to
   choose them yourself.

    ![Purpose step](../img/pat-wizard-purpose.png)

3. **Target** — restrict the token to the entities it should act on. Click **Add binding**,
   choose the type (organization, project, offering, resource, call…) and the entity. Add a row
   for each entity: one token can be restricted to several. Leave the list empty for a token that
   works everywhere you have a role.

    ![Restricting the token to an organization](../img/pat-wizard-restrictions.png)

4. **Permissions** — select what the token may do. Only permissions you hold yourself are listed;
   use the search box to find them.

    ![Choosing permissions](../img/pat-wizard-permissions.png)

5. **Limits** — give the token a name and an expiration date, and optionally the networks it may
   be used from (comma-separated CIDRs, such as `203.0.113.0/24`).

    ![Name and limits](../img/pat-wizard-limits.png)

6. **Review** — check what the token can do, then click **Create token**.

    ![Review](../img/pat-wizard-review.png)

7. Confirm it is you (see [Confirming your identity](#confirming-your-identity)). A dialog then
   shows your new token:

    ![Secret dialog](../img/pat-secret-dialog.png)

!!! warning
    Copy your token immediately. It will not be shown again. Use the copy button or copy the curl example directly.

### Confirming your identity

Creating or rotating a token asks you to confirm it is you, because holding your session is not
proof enough for a credential that outlives it. Enter your password, or use your passkey.

![Confirm it's you](../img/pat-reauthentication.png)

If you sign in only through your organization's identity provider (single sign-on) and have no
password or passkey in Waldur, there is nothing to confirm with yet. Waldur then lets you create
and rotate tokens without the step, and records each time in the audit log. This does not apply
to a token with the global **Staff access** or **Support access** permission: create a
[dedicated agent user](../service-provider-organization/site-agent-configuration.md#a-dedicated-agent-user-staff)
for an integration instead, or register a passkey.

## Using a token

Authenticate API requests by passing the token in the `Authorization` header:

```bash
curl -H "Authorization: Bearer YOUR_TOKEN" https://waldur.example.com/api/customers/
```

The token respects the **scope ceiling model**: effective permissions are the intersection of the token's scopes and your current roles. A token cannot grant more access than you have.

### Using a token with an AI client { data-requires="setting:MCP_ENABLED" }

AI clients that connect to Waldur's MCP server, such as Claude Code or Cursor, can sign in with a token instead of OAuth. The MCP server refuses some tokens that work on the REST API, such as a token restricted to specific entities. See [Use a personal access token](mcp-clients.md#use-a-personal-access-token) in the MCP guide.

## Managing tokens

### Viewing token details

Click on a token row to expand it and see:

- **Permissions** — human-readable list of granted permissions.
- **Bound to** — the entities the token is restricted to.
- **Last used from IP** — the IP address of the most recent API call.
- **Allowed networks** — where the token may be used from; **Edit allowed networks** in the row actions changes them.
- **Total usage count** — how many times the token has been used.

![Expanded details](../img/pat-expanded-details.png)

### Rotating a token

Open the row actions menu and select **Rotate**. This atomically revokes the current token and generates a new one with the same permissions, restrictions, networks and expiration date. The old token stops working immediately. Like creating a token, rotating asks you to confirm it is you.

![Row actions](../img/pat-row-actions.png)

### Revoking a token

Open the row actions menu and select **Revoke**. The token is permanently deactivated. Revoked tokens remain visible in the list with a red "Revoked" badge for audit purposes.

## Security notes

- Tokens are stored as SHA-256 hashes — Waldur never stores the plaintext.
- Expired tokens are automatically deactivated by a background process.
- If your account is deactivated, all your tokens are revoked automatically.
- You cannot create, rotate, or revoke tokens when authenticated via a PAT (session authentication required).
