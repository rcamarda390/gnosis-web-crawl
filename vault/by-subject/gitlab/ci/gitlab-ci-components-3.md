---
title: "CI/CD components: Use a component"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/components
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD components: Use a component."
relates_to: ["gitlab-ci-components", "gitlab-ci-components-2", "gitlab-ci-components-4"]
---

# CI/CD components

> Source: https://docs.gitlab.com/ci/components · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD components: Use a component.

## Use a component

Prerequisites:

If you are a member of a parent group that contains the current group or project:

- You must have the minimum role set by the visibility level of the project's parent group. For example, you must have the Reporter, Developer, Maintainer, or Owner role if a parent project is set to **Private**.

To add a component to a project's CI/CD configuration, use the [`include: component`](../yaml/_index.md#includecomponent)
keyword. The component reference is formatted as `<fully-qualified-domain-name>/<project-path>/<component-name>@<specific-version>`,
for example:

```yaml
include:
  - component: $CI_SERVER_FQDN/my-org/security-components/secret-detection@1.0.0
    inputs:
      stage: build
```

In this example:

- `$CI_SERVER_FQDN` is a [predefined variable](../variables/predefined_variables.md)
  for the fully qualified domain name (FQDN) matching the GitLab host.
  You can only reference components in the same GitLab instance as your project.
- `my-org/security-components` is the full path of the project containing the component.
- `secret-detection` is the component name that is defined as either a single file `templates/secret-detection.yml`
  or as a directory `templates/secret-detection/` containing a `template.yml`.
- `1.0.0` is the [version](#component-versions) of the component.

Pipeline configuration and component configuration are not processed independently.
When a pipeline starts, any included component configuration [merges](../yaml/includes.md#merge-method-for-include)
into the pipeline's configuration. If your pipeline and the component both contain configuration with the same name,
they can interact in unexpected ways.

## Use a component (cont. 1)

For example, two jobs with the same name would merge together into a single job.
Similarly, a component using `extends` for configuration with the same name as a job in your pipeline
could extend the wrong configuration. Make sure your pipeline and the component do not share
any configuration with the same name, unless you intend to [override](../yaml/includes.md#override-included-configuration-values)
the component's configuration.

To use GitLab.com components on a GitLab Self-Managed instance, you must
[mirror the component project](#use-a-gitlabcom-component-on-gitlab-self-managed).

> [!warning]
> If a component requires the use of tokens, passwords, or other sensitive data to function,
> be sure to audit the component's source code to verify that the data is only used to
> perform actions that you expect and authorize. You should also use tokens and secrets
> with the minimum permissions, access, or scope required to complete the action.
