# Keycloak

Waldur supports integration with [Keycloak](http://keycloak.org/) identity manager.

Below is a guide to configure Keycloak OpenID Connect client and Waldur intergration.

## Configuring Keycloak

Instructions below are aimed to provide a basic configuration of Keycloak, please refer to Keycloak documentation for full details.

1. Login to admin interface of Keycloak.
2. Create a new realm (or use existing)
 [![New realm](img/keycloak-add-realm.png)](img/keycloak-add-realm.png)
3. Open a menu with a list of clients.
 [![List clients](img/keycloak-client-list.png)](img/keycloak-client-list.png)
4. Add a new client for Waldur by clicking on `Create client` button.
 [![Add client](img/keycloak-add-client.png)](img/keycloak-add-client.png)
5. Make sure that `Client authentication` is enabled.
 [![Set access type](img/keycloak-client-access-type.png)](img/keycloak-client-access-type.png)
6. Set `Valid redirect URIs` to the callback URL of the Waldur API:

    ```text
    https://<waldur-api-host>/api-auth/keycloak/complete/
    ```

    The path is fixed, including the trailing slash, and Keycloak compares the whole URL, so
    use the scheme and host under which the Waldur API is reached. Do not use `*`: with a
    wildcard, Keycloak sends the authorization code to any URL that a login request names.

7. Set `Valid post logout redirect URIs` to the HomePort login page, for example
   `https://waldur.example.com/login/`. With `Enable post logout redirect` on (the default),
   Waldur sends signed-out users there, and Keycloak redirects only to registered URIs.
8. Copy secret code from `Credentials` tab.
 [![Secret code](img/keycloak-client-secret.png)](img/keycloak-client-secret.png)
9. You can find the settings required for configuration of Waldur under the following path on your Keycloak deployment (change `test-waldur` to the realm that you are using):  `/realms/test-waldur/.well-known/openid-configuration`
10. If you add protocol mappers of your own, for example for a group or role claim, check that
    `Add to userinfo` is on in each of them. Waldur reads `User claim`, `Extra fields` and the
    [role claim](./role-assignment-from-claims.md) from the UserInfo response only; a claim that
    is added to the tokens alone never reaches them.

## Configuring Waldur

Keycloak is configured in the user interface, not in `settings.py`.

1. Open **Administration → Configuration → Identity providers**.

    [![Identity providers](img/keycloak-identity-providers.png)](img/keycloak-identity-providers.png)

2. Open the Keycloak provider details through the `Edit` entry of its dropdown menu.

    [![HomePort provider details](img/keycloak-homeport.png)](img/keycloak-homeport.png)

3. Fill in `Client ID`, `Client secret` and `Discovery URL` from the steps above. For extra
   security, enable SSL, PKCE and post-logout redirect.

    Set `Extra scope` to `profile email`. Waldur always requests `openid` and adds only the
    scopes listed here. A new Keycloak client has `profile` and `email` as default client
    scopes, which Keycloak applies even when they are not requested, but if they are optional
    for the client, or with another OpenID Connect provider, the user then arrives without an
    email address or name. The **Discovery wizard** suggests this value from the scopes the
    provider publishes.

    Waldur fetches the discovery document itself and rejects a URL whose host resolves to a
    loopback, link-local or reserved address, with
    `URL host resolves to a disallowed address (127.0.0.1).` Private addresses and in-cluster
    service names are allowed, so point Waldur at the Keycloak service or a private address
    instead of `localhost`.

4. Map user attributes in the `… field` inputs. Each takes a space-separated list of claims, and
   the first claim the user has is used, for example `schac_home_organization affiliation org`.
   Claims are read from the UserInfo response and the validated ID token, with UserInfo taking
   precedence. `User claim` and `Extra fields` read UserInfo only. The **Re-discover** entry in
   the same menu (**Discovery wizard** before the provider is configured) suggests a mapping from
   the provider's published claims.

The Keycloak card is Waldur's generic OIDC provider, so other OpenID Connect providers are set up
the same way. See [Microsoft Entra ID](./entra-id.md) for a worked example.
