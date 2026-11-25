---
title: "CI/CD YAML syntax reference: include (cont. 4)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: include (cont. 4)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-4.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-6.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: include (cont. 4).

## include (cont. 4)

- include configuration is always evaluated based on the location of the file
  containing the include keyword, not the project running the pipeline. If a
  [nested include](https://docs.gitlab.com/ci/includes.md#use-nested-includes) is in a configuration file
  in a different project, include: local checks that other project for the file.
- When the pipeline starts, the .gitlab-ci.yml file configuration included by all methods is evaluated.
  The configuration is a snapshot in time and persists in the database. GitLab does not reflect any changes to
  the referenced .gitlab-ci.yml file configuration until the next pipeline starts.
- For any private project in include:project, the user running the pipeline must have at least the Reporter role.
  For internal projects, any authenticated non-external user can access the included files.
  For public projects, no membership is required.
  A not found or access denied error is displayed if the user does not have
  sufficient permissions on the included project.
- Be careful when including another project's CI/CD configuration file. No pipelines or notifications trigger when CI/CD configuration files change.
  From a security perspective, this is similar to pulling a third-party dependency. For the ref, consider:
  - Using a specific SHA hash, which should be the most stable option. Use the
    full 40-character SHA hash to ensure the desired commit is referenced, because
    using a short SHA hash for the ref might be ambiguous.
  - Using a fully qualified ref like refs/heads/<branch> or refs/tags/<tag> instead of
    a short name like main. A short name can match both a branch and a tag. If both exist,
    the file is retrieved from the tag, even if you intended to include the file from a
    protected branch with the same name.
  - Applying both [protected branch](https://docs.gitlab.com/user/project/repository/branches/protected.md) and [protected tag](https://docs.gitlab.com/user/project/protected_tags.md#prevent-tag-creation-with-branch-names) rules to

## include (cont. 5)

    the ref in the other project. Protected tags and branches are more likely to pass through change management before changing.

#### include:remote

Use include:remote with a full URL to include a file from a different location.

Keyword type: Global keyword.

Supported values:

A public URL accessible by an HTTP/HTTPS GET request:

- Authentication with the remote URL is not supported.
- The YAML file must have the extension .yml or .yaml.
- You can use [certain CI/CD variables](https://docs.gitlab.com/ci/includes.md#use-variables-with-include).

Example of include:remote:

```yaml
include:
  - remote: 'https://gitlab.com/example-project/-/raw/main/.gitlab-ci.yml'
```

Additional details:

- All [nested includes](https://docs.gitlab.com/ci/includes.md#use-nested-includes) are executed without context as a public user,
  so you can only include public projects or templates. No variables are available in the include section of nested includes.
- Be careful when including another project's CI/CD configuration file. No pipelines or notifications trigger
  when the other project's files change. From a security perspective, this is similar to
  pulling a third-party dependency. To verify the integrity of the included file, consider using the integrity keyword.
  If you link to another GitLab project you own, consider the use of both
  [protected branches](https://docs.gitlab.com/user/project/repository/branches/protected.md) and [protected tags](https://docs.gitlab.com/user/project/protected_tags.md#prevent-tag-creation-with-branch-names)
  to enforce change management rules.

#### include:template

Use include:template to include [.gitlab-ci.yml templates](https://gitlab.com/gitlab-org/gitlab/-/tree/master/lib/gitlab/ci/templates).

Keyword type: Global keyword.

Supported values:

- The filename of a CI/CD template, for example Auto-DevOps.gitlab-ci.yml.
- You can use [certain CI/CD variables](https://docs.gitlab.com/ci/includes.md#use-variables-with-include).

Example of include:template:
