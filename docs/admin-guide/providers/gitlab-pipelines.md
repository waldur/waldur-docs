# GitLab pipelines

## Overview

When a provider already builds its infrastructure with GitLab CI/CD pipelines, Waldur can sell
it without a dedicated integration. The GitLab pipeline plugin of the
[Waldur Site Agent](site-agent/index.md) runs the provider's pipeline for each order and
reports the outcome back to Waldur. What the pipeline receives is set in the agent
configuration, so a new pipeline-backed offering needs configuration, not code.

| Action in Waldur | Effect in GitLab |
|---|---|
| Create a resource | The offering's `create` pipeline runs; the order completes when it succeeds |
| Change limits or plan | The `update` pipeline runs with the resource as the order leaves it |
| Terminate the resource | The `terminate` pipeline runs; without one, the infrastructure is left in place |

A change of a resource option runs the `update` pipeline too when Waldur makes an order of
it, which the offering's `create_orders_on_resource_option_change` plugin option turns on.

An order stays in progress until its pipeline finishes. A failed pipeline fails the order, and
the error names the failed jobs and links the failed pipeline and its failed downstream
pipelines. Retrying the order in Waldur runs the pipeline again. Each pipeline is tagged with
the order it runs for, so a pipeline left running by one order is never taken over by another.

![The error of a failed order names the pipeline and its failed job](img/gitlab-pipeline-order-error.png)

![The failed pipeline in GitLab: the validate job failed and the later stages did not run](img/gitlab-pipeline-failed.png)

Pause and downscale are not supported, and usage is not reported: the agent knows what it
asked the pipeline to do, not what the pipeline built.

![The provider's order list with done, executing and erred orders](img/gitlab-pipeline-orders.png)

Setting up the integration takes three steps:

1. [Prepare the GitLab project](#prepare-the-gitlab-project) and a token for the agent.
2. [Create a Site Agent offering](#create-the-offering) in Waldur.
3. [Configure and run the agent](#configure-the-agent) with the token and the offering's UUID.

## Prepare the GitLab project

### What the pipeline must do

The plugin does not change the pipelines. They work with it when they:

- run for pipelines created through the API (`CI_PIPELINE_SOURCE == "api"`), either without a
  manual gate or with the gate's job named in the agent configuration, which then plays it;
- start downstream pipelines with `trigger: strategy: depend`, so that the triggered pipeline
  finishes only when they do;
- can safely run the same request twice: retrying a failed order runs it again, and so
  does a retry after the agent stopped while its pipeline ran to the end;
- fail when the requested change cannot be made, rather than succeed with a warning: success is
  reported to the consumer as done.

A pipeline can read each value from its own variable, mapped in the agent configuration, or
read the whole request as JSON from one variable, `WALDUR_CONTEXT`.

To show results to the consumer, such as an API address, a job of the pipeline the agent
starts (not of a downstream one) can publish them as a JSON or dotenv file in its
`artifacts:paths`. The agent stores the file on the resource and can turn its values into the
resource's endpoints.

### Create a token

Create a project access token with the `api` scope, with a role that GitLab allows to:

- run pipelines on the branch the agent uses. On a protected branch, that is a role allowed to
  push or merge to it, which is **Maintainer** under GitLab's default protection;
- set pipeline variables: the project's *Minimum role to use pipeline variables* must include it;
- read pipeline variables, play manual jobs and download artifacts (Developer or higher). The
  agent reads variables to find a pipeline it already started for an order and to run
  pipelines one at a time. A Developer sees only the variables of its own pipelines, so
  pipelines other users start are left alone.

A trigger job runs its downstream pipeline as the same user, so the token's user also needs
the right to run pipelines in every downstream project.

## Create the offering

Create a Site Agent offering (offering type `Marketplace.SiteAgent`) as described in the
[Site Agent documentation](site-agent/index.md), and note its UUID: the agent is bound to the
offering by it. Define what consumers choose when ordering, such as a size, as the offering's
order options. Templates read the choices as `resource.attributes`; those that are also
resource options, and so can be changed later, as `resource.options`.

### Name infrastructure after Waldur's identifiers

Name what the pipeline builds after an identifier Waldur generates, such as the resource slug,
the customer slug or a UUID, not after the resource name. A slug is unique, and once the
order runs only staff can change it; a name can be changed at any time, and two resources can
share it.

By default Waldur cuts a resource slug to 10 characters. For names people recognise, set the
offering's `resource_slug_max_length` plugin option, up to 40, or a `resource_slug_template`
such as `{customer_slug}-{counter_padded}`.

## Configure the agent

Install the agent as described in the [Site Agent documentation](site-agent/index.md), and add
the offering to its configuration with the `gitlab-pipeline` backend:

```yaml
offerings:
  - name: Team cluster
    waldur_api_url: https://waldur.example.com/api/
    waldur_api_token: <TOKEN>
    waldur_offering_uuid: <OFFERING_UUID>
    order_processing_backend: gitlab-pipeline
    backend_type: gitlab-pipeline
    backend_settings:
      gitlab_url: https://gitlab.example.com
      gitlab_token: <PROJECT_ACCESS_TOKEN>
      project: infrastructure/clusters
      ref: main
      resource_id: "{{ params.customer }}/{{ params.name }}"
      params:
        customer:
          value: "{{ resource.customer_slug }}"
          frozen: true
          required: true
          pattern: "[a-z0-9]([a-z0-9-]*[a-z0-9])?"
        name:
          value: "{{ resource.slug }}"
          frozen: true
          required: true
          pattern: "[a-z0-9]([a-z0-9-]*[a-z0-9])?"
        size:
          value: "{{ resource.attributes.size | default('small') }}"
      operations:
        create:
          variables:
            ACTION: apply
        update:
          variables:
            ACTION: apply
        terminate:
          variables:
            ACTION: destroy
```

- `resource_id` becomes the resource's backend ID. It is computed once, when the resource is
  created, and must be unique within the offering. Offerings that share a GitLab project
  need IDs that cannot collide, for example with a prefix per offering.
- `params` are named values computed from the order. Each can be required, typed, matched
  against a pattern or refused when it is one of a list of reserved values. An order waiting
  for the provider's approval that fails a check is rejected with the reason; an order Waldur
  approved on its own fails instead. Either way, no pipeline runs.
- A `frozen` param is stored on the resource at creation and reused by updates and
  termination, so a later rename cannot point a pipeline at other infrastructure.
- `operations` set the variables of each pipeline. An offering without an `update` operation
  rejects update orders.

![A create pipeline the agent started, waiting at a manual cleanup job](img/gitlab-pipeline-run.png)

Values reach the pipeline literally: the agent escapes `$`, so GitLab does not replace
`$NAME` in a resource name or an order option with a CI variable of the project.

When pipelines must not run at the same time, for instance because they all commit to one
repository, set a `concurrency_key`; the agent then starts one pipeline per key at a time.
A pipeline that has only unplayed manual jobs left does not hold its key, and neither does
one that has waited at a manual job for longer than `pipeline_timeout_minutes`. Any other
pipeline that holds the key that long fails the waiting order with a link to the pipeline:
finish or cancel it in GitLab, then retry the order.

A pipeline can report results back: when the offering names a job and an artifact in
`outputs`, the agent reads it after the pipeline succeeds, stores its values in the resource's
backend metadata next to the frozen params, and can turn them into the resource's access
endpoints.

![Access endpoints a resource got from its pipeline's outputs](img/gitlab-pipeline-resource-access.png)

![Backend metadata of a resource: the outputs, the frozen params and the last pipeline](img/gitlab-pipeline-backend-metadata.png)

The full list of settings, the template context, the variables the agent sets on every
pipeline and how results are read back are in the
[GitLab pipeline plugin README](https://code.opennodecloud.com/waldur/waldur-site-agent/-/blob/main/plugins/gitlab-pipeline/README.md).
