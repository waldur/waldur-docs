# Resource releases

Some offerings publish **releases** of what they deliver, such as versions of
a platform or a distribution. For such an offering you:

- choose a release when you order;
- see which release your resource runs;
- can ask to move the resource to another release.

The offering may give releases its own name, such as *Platform version*. That
name is used throughout the screens below.

## Choosing a release when ordering

The order form of such an offering has a step named after the offering's label
for releases. It lists the releases you may order, newest first, and selects
the newest stable one. Pre-releases are marked with their stability, such as
*Release candidate*. The changelog of the selected release is shown below the
list.

![Choosing a release on the order form](../img/resource-releases-order.png)

Whether you must choose a release, and whether pre-releases such as release
candidates are offered, is up to the provider.

## Seeing the release of a resource

The resource page shows the release the resource runs, under the offering
name. The **Resource metadata** tab shows it too.

![The release on the resource page](../img/resource-releases-summary.png)

## Changing the release

Use **Actions → Change release** on the resource. The action is named after
the offering's own label for releases, such as **Change Platform version**. It
is offered while the resource is in the OK state, unless the offering keeps
every resource on the release it was ordered with.

The dialog shows your current release and lists the releases you may move to,
each marked as an *Upgrade* or a *Downgrade*. When you select one, **What
changes** shows the changelog of every release the move brings in, from just
after your current release up to the one you chose. If you skip releases, you
see everything you are getting.

![Choosing the release to move to](../img/resource-releases-change.png)

Submitting the dialog creates an update order:

- It goes through the same approvals as other orders.
- It costs nothing, and does not change the resource's plan or limits.
- While the order is open, the resource is in the *Updating* state.
- The resource shows the new release only when the provider reports the
  change done. If the change fails, the resource keeps its release.
- Only one release change can be open at a time. While one is pending, the
  dialog shows it and does not let you submit another.

The provider decides which releases you can move to. Depending on the
offering, you may be limited to:

- patch releases of your current version;
- releases within the same major version;
- newer releases only.

A release the provider has deprecated can no longer be chosen. Resources that
run it keep running it.

!!! note
    Who can change a release: the same people who can change the resource's
    options, and who can create orders in its project.
