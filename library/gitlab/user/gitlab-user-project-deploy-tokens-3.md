---
title: "Deploy tokens: Pull images from a container registry"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/deploy_tokens
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Deploy tokens: Pull images from a container registry."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-deploy-tokens.md
  - by-subject/gitlab/user/gitlab-user-project-deploy-tokens-2.md
---

# Deploy tokens

> Source: https://docs.gitlab.com/user/project/deploy_tokens · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deploy tokens: Pull images from a container registry.

## Pull images from a container registry

You can use a deploy token to pull images from a container registry.

Prerequisites:

- A deploy token with the read_registry scope.

Example of using a deploy token to pull images from a container registry:

```shell
echo "$DEPLOY_TOKEN" | docker login -u <username> --password-stdin registry.example.com
docker pull $CONTAINER_TEST_IMAGE
```

## Push images to a container registry

You can use a deploy token to push images to a container registry.

Prerequisites:

- A deploy token with the read_registry and write_registry scopes.

Example of using a deploy token to push an image to a container registry:

```shell
echo "$DEPLOY_TOKEN" | docker login -u <username> --password-stdin registry.example.com
docker push $CONTAINER_TEST_IMAGE
```

## Pull packages from a package registry

You can use a deploy token to pull packages from a package registry.

Prerequisites:

- A deploy token with the read_package_registry scope.

For the [package type of your choice](https://docs.gitlab.com/packages/package_registry/supported_functionality.md#authenticate-with-the-registry), follow the authentication
instructions for deploy tokens.

Example of installing a NuGet package from a GitLab registry:

```shell
nuget source Add -Name GitLab -Source "https://gitlab.example.com/api/v4/projects/10/packages/nuget/index.json" -UserName <username> -Password <deploy_token>
nuget install mypkg.nupkg
```

## Push packages to a package registry

You can use a deploy token to push packages to a GitLab package registry.

Prerequisites:

- A deploy token with the write_package_registry scope.

For the [package type of your choice](https://docs.gitlab.com/packages/package_registry/supported_functionality.md#authenticate-with-the-registry), follow the authentication
instructions for deploy tokens.

Example of publishing a NuGet package to a package registry:

```shell
nuget source Add -Name GitLab -Source "https://gitlab.example.com/api/v4/projects/10/packages/nuget/index.json" -UserName <username> -Password <deploy_token>
nuget push mypkg.nupkg -Source GitLab
```

## Pull images from the dependency proxy

You can use a deploy token to pull images from the dependency proxy.
Prerequisites:

- For Dependency Proxy: read_registry and write_registry scopes.
- For the virtual registry: read_virtual_registry and write_virtual_registry scopes.

Follow the dependency proxy [authentication instructions](https://docs.gitlab.com/packages/dependency_proxy/_index.md).
