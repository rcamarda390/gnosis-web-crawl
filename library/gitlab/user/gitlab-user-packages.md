---
title: "Packages and Registries"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/packages
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Packages and Registries."
relates_to:
---

# Packages and Registries

> Source: https://docs.gitlab.com/user/packages · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Packages and Registries.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

The GitLab [package registry](https://docs.gitlab.com/user/package_registry/_index.md) acts as a private or public registry
for a variety of common package managers. You can publish and share
packages, which can be consumed as a dependency in downstream projects.

## Container registry

The GitLab [Container Registry](https://docs.gitlab.com/user/container_registry/_index.md) is a secure and private registry for container images. It's built on open source software and completely integrated within GitLab. Use GitLab CI/CD to create and publish images. Use the GitLab [API](https://docs.gitlab.com/api/container_registry.md) to manage the registry across groups and projects.

## Terraform Module Registry

The GitLab [Terraform Module Registry](https://docs.gitlab.com/user/terraform_module_registry/_index.md) is a secure and private registry for Terraform modules. You can use GitLab CI/CD to create and publish modules.

## Virtual registry

The GitLab [virtual registry](https://docs.gitlab.com/user/virtual_registry/_index.md) provides advanced caching, proxying, and distribution features to improve package management from external registries in GitLab.

## Dependency Proxy

The [Dependency Proxy](https://docs.gitlab.com/user/dependency_proxy/_index.md) is a local proxy for frequently-used upstream images and packages.
