---
title: "Pipeline security: Docker images"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/pipeline_security
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Pipeline security: Docker images."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-pipeline-security.md
  - by-subject/gitlab/ci/gitlab-ci-pipeline-security-3.md
---

# Pipeline security

> Source: https://docs.gitlab.com/ci/pipeline_security · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Pipeline security: Docker images.

## Docker images

Use SHA digests for Docker images whenever possible to ensure client-side integrity verification.
For example:

- Node:
  - Use: image: node@sha256:0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef
  - Instead of: image: node:latest
- Python:
  - Use image: python@sha256:9876543210abcdef9876543210abcdef9876543210abcdef9876543210abcdef
  - Instead of: image: python:3.9

You can find the SHA digest of an image with a specific tag using:

```shell
docker pull node:18.17.1
docker images --digests node:18.17.1
```

Prefer to pull from container registries that protect image integrity:

- Use [protected container repositories](https://docs.gitlab.com/user/packages/container_registry/container_repository_protection_rules.md)
  to restrict which users can make changes to container images in your container repository.
- Use [protected tags](https://docs.gitlab.com/user/packages/container_registry/protected_container_tags.md)
  to control who can push and delete container tags.
- Use [immutable tags](https://docs.gitlab.com/user/packages/container_registry/immutable_container_tags.md)
  to prevent container tags from being updated or deleted. Ultimate only.

When possible, avoid using variables in container references as they can be modified to point to malicious images.
For example:

- Prefer:
  - image: my-registry.example.com/node:18.17.1
- Instead of:
  - image: ${CUSTOM_REGISTRY}/node:latest
  - image: node:${VERSION}

If a project rebuilds an image with the same tag, the tag points to a new digest.
The registry can later delete the old manifest, and jobs that pin the old digest then fail to fetch the image.
To pin these images by digest, you can:

1. Copy the image into a container registry you control.
1. Protect the copy using one of the available protection methods.
1. Pin the digest from that copy in your registry.

You must manually update your stored copy when the original image changes and you want the new version.

## Docker images (cont. 1)

If a project rebuilds images too frequently, it might be impractical to keep up with the changes.
For example, [official GitLab security scanners](by-subject/gitlab/user/gitlab-user-application-security-secure-your-application.md)
rebuild every day to ensure the base images have the latest patches. If you choose to
fetch a tagged version instead of a SHA digest, ensure the container registry is trusted.

## Package dependencies

You should lock down package dependencies in your jobs. Use exact versions, defined in lock files:

- npm:
  - Use: npm ci
  - Instead of: npm install
- yarn:
  - Use: yarn install --frozen-lockfile
  - Instead of: yarn install
- Python:
  - Use:
    - pip install -r requirements.txt --require-hashes
    - pip install -r requirements.lock
  - Instead of: pip install -r requirements.txt
- Go:
  - Use exact versions from go.sum:
    - go mod verify
    - go mod download
  - Instead of: go get ./...

For example, in a CI/CD job:

```yaml
javascript-job:
  script:
    - npm ci
```

## Shell commands and scripts

When installing tools in a job, always specify and verify exact versions.
For example, in a Terraform job:

```yaml
terraform_job:
  script:
    # Download specific version
    - |
      wget https://releases.hashicorp.com/terraform/1.5.7/terraform_1.5.7_linux_amd64.zip
      # IMPORTANT: Always verify checksums
      echo "c0ed7bc32ee52ae255af9982c8c88a7a4c610485cf1d55feeb037eab75fa082c terraform_1.5.7_linux_amd64.zip" | sha256sum -c
      unzip terraform_1.5.7_linux_amd64.zip
      mv terraform /usr/local/bin/
    # Use the installed version
    - terraform init
    - terraform plan
```

## Version management tools

Use version managers when possible:

```yaml
node_build:
  script:
    # Use nvm to install and use a specific Node version
    - |
      nvm install 16.15.1
      nvm use 16.15.1
    - node --version  # Verify version
    - npm ci
    - npm run build
```
