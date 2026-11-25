---
title: "Get started deploying and releasing your application"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/get_started/get_started_deploy_release
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Get started deploying and releasing your application."
relates_to:
  - by-subject/gitlab/user/gitlab-user-get-started-get-started-deploy-release-2.md
---

# Get started deploying and releasing your application

> Source: https://docs.gitlab.com/user/get_started/get_started_deploy_release · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Get started deploying and releasing your application.

Start with previewing your application, and end with deploying
it to production in front of your users. Manage containers and packages, use
continuous integration to deliver your application, and use feature flags
and incremental rollouts to release the application in a controlled manner.

These processes are part of a larger workflow:

Diagram of the main things to do in GitLab with the "Deploy and release your app" section highlighted.

## Step 1: Store and access your project's artifacts

Use packages and registries to store and distribute your project's dependencies,
libraries, and other artifacts securely in GitLab.

The package registry supports various package formats, including Maven,
NPM, NuGet, PyPI, and Conan. It provides a centralized location to store
and distribute packages across your projects. Integrate the package registry
with GitLab CI/CD pipelines to automate package publishing and ensure smooth
development and deployment workflows.

The container registry serves as a private registry for Docker images.
Use it to store, manage, and distribute Docker and OCI images in your organization, or publicly.
Integrate the container registry with GitLab CI/CD to build, test, and deploy containerized
applications.

For more information, see:

- [Packages and registries](by-subject/gitlab/user/gitlab-user-packages.md)

## Step 2: Deploy your application across environments

Use environments to manage and track your application's
deployments across different stages (for example, development, staging,
and production). Each environment can have its own unique configuration,
variables, and deployment settings.

After you set up your environments, you can monitor them. While you
primarily monitor your deployments in the location where you deployed them
(for example, in AWS), GitLab also provides dashboards.
You can monitor your live cluster state in the GitLab UI if you deploy to Kubernetes.

You can also create temporary environments as part of merge requests.
Team members can then review and test changes before committing changes to
the main branch. These temporary environments are called review apps.

For more information, see:

- [Environments](by-subject/gitlab/ci/gitlab-ci-environments.md)
- [Deploy to AWS](https://docs.gitlab.com/ci/cloud_deployment/_index.md)
- [Deploy to Kubernetes](by-subject/gitlab/user/gitlab-user-clusters-agent.md)
- [Dashboard for Kubernetes](https://docs.gitlab.com/ci/environments/kubernetes_dashboard.md)
- [Environments Dashboard](https://docs.gitlab.com/ci/environments/environments_dashboard.md)
- [Operations Dashboard](https://docs.gitlab.com/user/operations_dashboard/_index.md)
- [Review apps](https://docs.gitlab.com/ci/review_apps/_index.md)

## Step 3: Stay compliant with continuous delivery features

To maintain the stability and integrity of your production systems by
preventing accidental or unauthorized deployments, use protected environments.
They provide a way to secure and control deployments to critical environments like production.
By defining protected environments, you can restrict access to specific users or roles,
ensuring that only those who are authorized can deploy changes.

Deployment safety is part of the continuous delivery pipeline and helps ensure the reliability
and security of your deployments. GitLab provides built-in safety mechanisms,
like automatic rollbacks in case of deployment failures, and the ability to define custom
health checks to verify the success of a deployment.

Deployment approvals add an extra layer of control and collaboration to your deployment process.
You can define approval rules that require designated approvers to review and approve deployments
before they can proceed. Approvals can be set up based on different criteria, like the environment,
the branch, or the specific changes being deployed.

For more information, see:

- [Protected environments](https://docs.gitlab.com/ci/environments/protected_environments.md)
- [Deployment safety](https://docs.gitlab.com/ci/environments/deployment_safety.md)
- [Deployment approvals](https://docs.gitlab.com/ci/environments/deployment_approvals.md)
