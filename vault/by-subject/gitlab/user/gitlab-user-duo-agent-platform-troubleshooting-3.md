---
title: "Troubleshooting the GitLab Duo Agent Platform: Group membership locked"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Troubleshooting the GitLab Duo Agent Platform: Group membership locked."
relates_to: ["gitlab-user-duo-agent-platform-troubleshooting", "gitlab-user-duo-agent-platform-troubleshooting-2", "gitlab-user-duo-agent-platform-troubleshooting-4"]
---

# Troubleshooting the GitLab Duo Agent Platform

> Source: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Troubleshooting the GitLab Duo Agent Platform: Group membership locked.

## Group membership locked

If [membership is locked](../group/access_and_permissions.md#prevent-members-from-being-added-to-projects-in-a-group) for the top-level group, foundational flows silently fail because the service account cannot be
added to the required projects.

To resolve this issue:

1. In the top bar, select **Search or go to** and find your top-level group.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **Permissions and group features**.
1. Clear the **Users cannot be added to projects in this group** checkbox, then select **Save changes**.
1. [Turn off foundational flows](flows/foundational_flows/_index.md#turn-foundational-flows-on-or-off), then select **Save changes**.
1. Turn the foundational flows back on, then select **Save changes**.
1. Select the **Users cannot be added to projects in this group** checkbox, then select
   **Save changes**.

## Default GitLab Duo namespace not set

In GitLab 18.3 and later, when you belong to multiple GitLab Duo namespaces and
no default namespace is set, the GitLab Duo Agent Platform is turned off.

In GitLab 18.8 and earlier, you might see the following error message:

```plaintext
Something went wrong while requesting a review from GitLab Duo.
```

In GitLab 18.9 and later, you might get a namespace-related error.

To resolve this issue, [set a default GitLab Duo namespace](../profile/preferences.md#set-a-default-gitlab-duo-namespace).

## Error: `SSL certificate OpenSSL verify result: unable to get local issuer certificate (20)`

On GitLab Self-Managed instances that use custom or self-signed CA certificates, this message might display when GitLab Duo Agent Platform jobs fail during
the initial `git clone` (the `get_sources` phase).

This happens because GitLab Duo Agent Platform jobs set `GIT_CONFIG_GLOBAL=/dev/null` and `GIT_CONFIG_NOSYSTEM=1`
to harden the agent sandbox. These variables prevent Git from reading system and global configuration files.
This breaks the runner's mechanism for injecting CA certificate paths during `get_sources`.

CI/CD jobs that do not execute flows are not affected. This issue is specific to workload pipelines for the GitLab Duo Agent Platform.

To resolve this issue, in the [`config.toml`](https://docs.gitlab.com/runner/configuration/advanced-configuration/) file, set the `GIT_SSL_CAINFO` environment variable at the runner level,
and mount the CA certificate into the container:

```toml
[[runners]]
  environment = ["GIT_SSL_CAINFO=/etc/gitlab-runner/certs/ca.crt"]
  [runners.docker]
    volumes = ["/path/to/your/ca-bundle.crt:/etc/gitlab-runner/certs/ca.crt:ro"]
```

Replace `/path/to/your/ca-bundle.crt` with the path to your CA certificate bundle on the runner host.
The file must be a PEM-formatted CA bundle that contains your root CA and any intermediate certificates.

You might expect to set this as a CI/CD variable, but custom CI/CD variables are
[not available](flows/execution/execution-variables.md#custom-cicd-variables) in GitLab Duo Agent Platform jobs.
You must use the runner's `config.toml` `environment` directive instead.

To connect GitLab Duo CLI to your GitLab instance over a custom CA, add `NODE_EXTRA_CA_CERTS`
to the same `environment` line:

```toml
[[runners]]
  environment = [
    "GIT_SSL_CAINFO=/etc/gitlab-runner/certs/ca.crt",
    "NODE_EXTRA_CA_CERTS=/etc/gitlab-runner/certs/ca.crt"
  ]
  [runners.docker]
    volumes = ["/path/to/your/ca-bundle.crt:/etc/gitlab-runner/certs/ca.crt:ro"]
```
