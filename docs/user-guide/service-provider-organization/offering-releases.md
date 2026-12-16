# Offering releases

An offering can publish **releases** of what it delivers, such as the versions
of a Kubernetes distribution, an appliance or a managed service build. Customers
then:

- pick a release when they order;
- see the release their resource runs;
- ask to move the resource to another release, within rules the provider sets.

Each release has a version and a changelog written in markdown, so customers
can see what a release contains before they choose it.

Releases are optional and off by default. An offering that does not turn them
on behaves exactly as before.

## Turning releases on

Open the offering's edit page and go to **Integration** → **Operations** →
**Resource lifecycle**. Turn on **Publish releases**. The offering's edit page
then has a **Releases** tab, with the release list and the rules for changing
a release. In its **Release settings**:

| Setting | What it does |
|---------|--------------|
| **Release changes** | Which releases a resource may move to: *Any*, *Minor* (same major version), *Patch* (same major.minor version) or *None* (a resource keeps the release it was ordered with). |
| **Allow moving to an earlier release** | A resource may also move to an earlier release. Off by default. |
| **Minimum stability** | The least stable release customers may order or move to: *Stable*, *Release candidate*, *Beta* or *Alpha*. |

![Release settings and the release list of an offering](../img/offering-releases-settings.png)

## Let customers pick a release

Customers pick a release through an input of the order form. On the
offering's **User input** tab, add an input of the **Release** type:

- its **label** is what customers see a release called, such as *Platform
  version*; the same name is used on resources and orders;
- **Required** makes every order name a release;
- its place in the list, and its group, decide where the picker appears on
  the order form.

The picker lists the available releases that are at least as stable as the
offering's minimum stability, newest first, and starts at the newest stable
one. It shows the changelog of the release picked. An offering has at most one
Release input, and it can't be a resource option: a resource's release is
changed with its own action, as described below. A Release input is always
shown, so it takes no **Show only when** rule.

Until the offering has a Release input, its Releases tab warns that customers
cannot pick a release yet. While **Publish releases** is off, a Release input
is left out of the order form, and out of resource requests made through a
call.

!!! tip "A Kubernetes version that comes with the release"
    Where the release decides the Kubernetes version of a cluster, turn off
    **Customers pick the Kubernetes version** in the settings of the offering's
    **Kubernetes Cluster Configuration** input. The order form then asks for no
    version.

!!! note "Which offerings can publish releases"
    Releases need someone to deliver them. They are available
    for offerings whose orders the provider handles in Waldur (*Basic*
    offerings) and for offerings run by a site agent, as described below.
    Other integrations forward orders to systems that know no releases, so
    **Publish releases** cannot be turned on for them.

!!! note "Offerings run by a site agent"
    A site agent installs releases only if its backend supports them and the
    offering's agent configuration turns on **Carry out releases**. It then
    reports the `release_changes` capability to Waldur.

    You can publish releases without it, but Waldur warns you, in the
    **Publish releases** dialog and on the **Releases** tab:

    - customers can order a release, but the agent creates the resource
      without installing it. Make sure each new resource runs the release its
      order names, because Waldur shows that release on the resource;
    - customers cannot change the release of an existing resource. An agent
      older than 1.0.8 would mark the change done without making it, and a
      newer one would fail it.

    The warning goes away, and release changes become available, once every
    agent that processes the offering's orders reports the capability.

    Site agent 1.0.8 fails an order that names a release its backend does not
    support. Upgrade to a later version before you publish releases this way.

## Add a release

Use **Add release** under the release list and fill in:

- **Version**: a [SemVer 2.0.0](https://semver.org/) version, with or without
  a leading `v`, such as `v1.0.0`, `1.35.3` or `v1.1.0-rc.2`. It cannot be
  changed later.
- **Status**: *Available*, or *Deprecated* (see below).
- **Released at**: when the release was published. Optional.
- **Minimum version to upgrade from**: if set, only resources that run this
  version or a later one can move to the release. Use it when a release cannot
  be reached directly from older ones. Optional.
- **Changelog**: what the release brings, written in the markdown editor.
  Customers see it on the order form and when they change a release.

![Adding a release with its changelog](../img/offering-releases-add.png)

### How versions are ordered

Releases are ordered by SemVer precedence, newest first. A pre-release sorts
before the release it leads to:

```text
v1.0.0-alpha.1 < v1.0.0-beta.1 < v1.0.0-rc.1 < v1.0.0-rc.2 < v1.0.0
```

A release's **stability** comes from its pre-release part:

- no pre-release part: *Stable*;
- a part that starts with `rc`: *Release candidate*;
- `beta`: *Beta*;
- `alpha`, or anything else: *Alpha*.

Build metadata after a `+` does not take part in the order, so `v1.0.0` and
`1.0.0+build.5` rank the same, and an offering cannot publish both.

Orders and release changes must name a release exactly as it was published:
`1.0.0` does not name a release published as `v1.0.0`.

## Retiring a release

Each release in the list has an actions menu with **Edit**, **Deprecate** (or
**Make available**) and **Delete**. Expand a row to read its changelog.

- **Deprecate** a release to stop new orders and moves to it. Resources that
  run it keep it and can still move away from it.
- **Delete** a release only when no active resource runs it and no unfinished
  order asks for it. Otherwise the deletion is refused, and you can deprecate
  the release instead.

## Which moves are allowed

A resource can move to a release when all of these hold:

- the release is available, not deprecated;
- it is at least as stable as the minimum stability;
- the upgrade policy allows it: *Patch* keeps the major and minor version,
  *Minor* keeps the major version, and *None* allows no moves at all;
- it is newer than the current release, or moving to an earlier release is
  allowed;
- the resource runs at least the release's minimum version to upgrade from,
  if one is set.

A resource that has no release yet can move to any release customers may
order.

On the resource, the actions menu has **Change** followed by the offering's
release label, such as **Change Platform version**. It appears only for
offerings that publish releases. It is greyed out, with the reason next to it,
when the resource cannot move to another release now:

- the upgrade policy is *None*;
- no release can replace the current one under the rules above;
- an earlier release change, or an option change, is not finished yet;
- the resource is not in the OK state;
- the offering runs through a site agent that does not support release
  changes, or through another integration that cannot carry them out.

## Carrying out a release change

A change of release is an **update order** on the resource: an option change
that holds only the release. It goes through the offering's usual approval
steps. It costs nothing, and it changes neither
the plan nor the limits.

Waldur does not upgrade anything itself. Once approved, the order stays in
the **Executing** state until whoever runs the offering reports the result:

- a provider without an agent marks the order **done** when the upgrade is
  finished, or **erred** if it failed;
- an offering integrated through the site agent gets the order as it gets
  other update orders.

The resource records the new release only when the order is done. If the order
fails, the resource keeps the release it runs.

A release change is an order of the type *Change resource release*. Its
details show the previous and the requested release.

![A release change order, waiting for the provider](../img/offering-releases-order.png)

## Through the API

| What | Endpoint |
|------|----------|
| Releases | `/api/marketplace-offering-releases/` (filter with `offering_uuid`) |
| Settings | `plugin_options` of the offering, through `update_integration`: `releases_enabled`, `release_upgrade_policy`, `release_allow_downgrade`, `release_minimum_stability` |
| Release input | An order option of the `release` type named `release_version`, in the offering's `options`. Its `label` names a release, and `required` makes an order name one. |
| Release of a new order | `attributes.release_version` when creating an order |
| Release of a resource | `options.release_version` of the resource. A new resource starts with the release its order named. |
| Allowed moves of a resource | `GET /api/marketplace-resources/{uuid}/release_targets/`. When the resource cannot move now, `change_refusal` says why. |
| Change a release | `POST /api/marketplace-resources/{uuid}/switch_release/` with `release_version`. It creates an option-change order whose `old_options` and `new_options` hold only `release_version`. When it is done, the resource's `options.release_version` is the new release. |

`release_version` is a reserved name: only the offering's Release input, an
order option of the `release` type, can use it, and no resource option can. `update_options` cannot change the release, and a release
change cannot change any other option.

