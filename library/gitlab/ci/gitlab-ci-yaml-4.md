---
title: "CI/CD YAML syntax reference: include (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: include (cont. 2)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-3.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-5.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: include (cont. 2).

## include (cont. 2)

- [Use a CI/CD component](by-subject/gitlab/ci/gitlab-ci-components.md).

#### include:local

Use include:local to include a file that is in the same repository and branch as the configuration file containing the include keyword.
Use include:local instead of symbolic links.

Keyword type: Global keyword.

Supported values:

A full path relative to the root directory (/):

- The YAML file must have the extension .yml or .yaml.
- You can [use * and ** wildcards in the file path](https://docs.gitlab.com/ci/includes.md#use-includelocal-with-wildcard-file-paths).
- You can use [certain CI/CD variables](https://docs.gitlab.com/ci/includes.md#use-variables-with-include).

Example of include:local:

```yaml
include:
  - local: '/templates/.gitlab-ci-template.yml'
```

You can also use shorter syntax to define the path:

```yaml
include: '.gitlab-ci-production.yml'
```

Additional details:

- The .gitlab-ci.yml file and the local file must be on the same branch.
- You can't include local files through Git submodules paths.
- include configuration is always evaluated based on the location of the file
  containing the include keyword, not the project running the pipeline. If a
  [nested include](https://docs.gitlab.com/ci/includes.md#use-nested-includes) is in a configuration file
  in a different project, include: local checks that other project for the file.

#### include:project

To include files from another private project on the same GitLab instance,
use include:project and include:file.

Keyword type: Global keyword.

Supported values:

## include (cont. 3)

- include:project: The full GitLab project path.
- include:file A full file path, or array of file paths, relative to the root directory (/).
  The YAML files must have the .yml or .yaml extension.
- include:ref: Optional. The ref to retrieve the file from. Defaults to the HEAD of the project
  when not specified. Can be a branch name, tag name, or commit SHA. To avoid ambiguity between
  branches and tags with the same name, use a fully qualified ref like refs/heads/<branch>
  or refs/tags/<tag>.
- You can use [certain CI/CD variables](https://docs.gitlab.com/ci/includes.md#use-variables-with-include).

Example of include:project:

```yaml
include:
  - project: 'my-group/my-project'
    file: '/templates/.gitlab-ci-template.yml'
  - project: 'my-group/my-subgroup/my-project-2'
    file:
      - '/templates/.builds.yml'
      - '/templates/.tests.yml'
```

You can also specify a ref:

```yaml
include:
  - project: 'my-group/my-project'
    ref: refs/heads/main                           # Git branch, fully qualified
    file: '/templates/.gitlab-ci-template.yml'
  - project: 'my-group/my-project'
    ref: refs/tags/v1.0.0                          # Git tag, fully qualified
    file: '/templates/.gitlab-ci-template.yml'
  - project: 'my-group/my-project'
    ref: main                                      # Git branch or tag, short form
    file: '/templates/.gitlab-ci-template.yml'
  - project: 'my-group/my-project'
    ref: 787123b47f14b552955ca2786bc9542ae66fee5b  # Git SHA
    file: '/templates/.gitlab-ci-template.yml'
```

Additional details:
