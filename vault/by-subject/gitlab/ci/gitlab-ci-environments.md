---
title: "Environments"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/environments
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Environments."
relates_to: ["gitlab-ci-environments-2"]
---

# Environments

> Source: https://docs.gitlab.com/ci/environments · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Environments.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

A GitLab environment represents a specific deployment target for your application, like development, staging, or production. Use it to manage different configurations and deploy code during various stages of your software lifecycle.

With environments, you:

- Keep your deployment process consistent and repeatable
- Track what code is deployed where
- Roll back to previous versions when problems occur
- Protect sensitive environments from unauthorized changes
- Control deployment variables per environment to maintain security boundaries
- Monitor environment health and get alerts if something goes wrong

## View environments and deployments

Prerequisites:

- In a private project, you must have the Reporter, Developer, Maintainer, or Owner role. See [Environment permissions](#environment-permissions).

You can view a list of environments for a given project in a few ways:

- On the project's overview page, if at least one environment is available (that is, not stopped).

  ![A project overview page displaying the number of available environments as an incremental counter.](img/environments_project_home_v15_9.png)

- In the left sidebar, select **Operate** > **Environments**. The environments are displayed.

  ![A list of available environments in a GitLab project, showing environment names, statuses, and other relevant details.](img/environments_list_v14_8.png)

- To view a list of deployments for an environment, select the environment name,
  for example, `staging`. Deployments show up in this list only after a deployment job has created them.

  ![A list of deployments for a selected environment, displaying deployment history and related details.](img/deployments_list_v13_10.png)

- To view a list of all manual jobs in a deployment pipeline, select the **Run** ({{< icon name="play" >}}) dropdown list.

  ![Viewing a manual job in a deployment pipeline](img/view_manual_jobs_v17_10.png)

## Environment URL

The [environment URL](../yaml/_index.md#environmenturl) is displayed in a few
places in GitLab:

- In a merge request as a link:

  ![Environment URL in merge request](img/environments_mr_review_app_v11_10.png)

- In the Environments view as a button:

  ![Open live environment from environments view](img/environments_open_live_environment_v14_8.png)

- In the Deployments view as a button:

  ![Environment URL in deployments](img/deployments_view_v11_10.png)

You can see this information in a merge request if:

- The merge request is eventually merged to the default branch (usually `main`).
- That branch also deploys to an environment (for example, `staging` or `production`).

For example:

![Environment URLs in merge request](img/environments_link_url_mr_v10_1.png)

#### Go from source files to public pages

With GitLab [Route Maps](../review_apps/_index.md#route-maps), you can go directly
from source files to public pages in the environment set for review apps.

## Types of environments

An environment is either static or dynamic.

Static environments:

- Are usually reused by successive deployments.
- Have static names. For example, `staging` or `production`.
- Are created manually or as part of a CI/CD pipeline.

Dynamic environments:

- Are usually created in a CI/CD pipeline and are used by only a single deployment, then either stopped or deleted.
- Have dynamic names, usually based on the value of a CI/CD variable.
- Are a feature of [review apps](../review_apps/_index.md).

An environment has one of three states, depending on whether its [stop job](../yaml/_index.md#environmenton_stop) has run:

- `available`: The environment exists. There might be a deployment.
- `stopping`: The _on stop job_ has started. This state does not apply when there is no on stop job defined.
- `stopped`: Either the _on stop job_ has run, or a user manually stopped the job.
