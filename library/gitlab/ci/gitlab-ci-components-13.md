---
title: "CI/CD components: Troubleshooting"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/components
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD components: Troubleshooting."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-components.md
  - by-subject/gitlab/ci/gitlab-ci-components-12.md
---

# CI/CD components

> Source: https://docs.gitlab.com/ci/components · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD components: Troubleshooting.

## Troubleshooting

### content not found message

You might see this error if you use the ~latest or a partial semantic
version qualifier to reference a component hosted by a catalog project:

```plaintext
This GitLab CI configuration is invalid: Component 'gitlab.com/my-namespace/my-project/my-component@~latest' - content not found
```

The ~latest qualifier refers to the latest semantic version of the catalog resource.
To resolve this issue, create a new release.

### Error: Build component error: Spec must be a valid json schema

If a component has invalid formatting, you might get an error like
Build component error: Spec must be a valid json schema when you create a release.

This error can be caused by an empty spec:inputs section. If your configuration
does not use any inputs, you can make the spec section empty instead. For example:

```yaml
spec:
---

my-component:
  script: echo
```
