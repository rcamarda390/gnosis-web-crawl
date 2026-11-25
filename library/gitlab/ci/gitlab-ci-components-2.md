---
title: "CI/CD components: Directory structure"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/components
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD components: Directory structure."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-components.md
  - by-subject/gitlab/ci/gitlab-ci-components-3.md
---

# CI/CD components

> Source: https://docs.gitlab.com/ci/components · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD components: Directory structure.

## Directory structure

The repository must contain:

- A README.md Markdown file documenting the details of all the components in the repository.
- A top level templates/ directory that contains all the component configurations.
  In this directory, you can:
  - Use single files ending in .yml for each component, like templates/secret-detection.yml.
  - Create subdirectories with a template.yml for each component,
    like templates/secret-detection/template.yml. Only the template.yml file is used by other projects
    using the component. Other files in these directories are not released with the component,
    but can be used for things like tests or building container images.

Component filenames and subdirectory names can contain letters, numbers, underscores (_), hyphens (-), and periods (.).
For example, templates/secret-detection.enterprise.yml and templates/secret-detection.enterprise/template.yml are valid component filenames.

> [!note]
> Optionally, each component can also have its own README.md file that provides more detailed information, and can be linked from the top-level README.md file. This helps to provide a better overview of your component project and how to use it.

You should also:

- Configure the project's .gitlab-ci.yml to test the components
  and release new versions.
- Add a LICENSE.md file with a license of your choice that covers the usage of your component.
  For example the [MIT](https://opensource.org/license/mit) or [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0#apply)
  open source licenses.

For example:

- If the project contains a single component, the directory structure should be similar to:

  ```plaintext
  ├── templates/
  │   └── my-component.yml
  ├── LICENSE.md
  ├── README.md
  └── .gitlab-ci.yml
  ```

- If the project contains multiple components, then the directory structure should be similar to:

## Directory structure (cont. 1)

  ```plaintext
  ├── templates/
  │   ├── my-component.yml
  │   └── my-other-component/
  │       ├── template.yml
  │       ├── Dockerfile
  │       └── test.sh
  ├── LICENSE.md
  ├── README.md
  └── .gitlab-ci.yml
  ```

  In this example:

  - The my-component component's configuration is defined in a single file.
  - The my-other-component component's configuration contains multiple files in a directory.
    Only the template.yml file can be used by other projects using the component.

## Use a component

Prerequisites:

If you are a member of a parent group that contains the current group or project:

- You must have the minimum role set by the visibility level of the project's parent group. For example, you must have the Reporter, Developer, Maintainer, or Owner role if a parent project is set to Private.

To add a component to a project's CI/CD configuration, use the [include: component](by-subject/gitlab/ci/gitlab-ci-yaml.md)
keyword. The component reference is formatted as <fully-qualified-domain-name>/<project-path>/<component-name>@<specific-version>,
for example:

```yaml
include:
  - component: $CI_SERVER_FQDN/my-org/security-components/secret-detection@1.0.0
    inputs:
      stage: build
```

In this example:

- $CI_SERVER_FQDN is a [predefined variable](https://docs.gitlab.com/variables/predefined_variables.md)
  for the fully qualified domain name (FQDN) matching the GitLab host.
  You can only reference components in the same GitLab instance as your project.
- my-org/security-components is the full path of the project containing the component.
- secret-detection is the component name that is defined as either a single file templates/secret-detection.yml
  or as a directory templates/secret-detection/ containing a template.yml.
- 1.0.0 is the version of the component.

Pipeline configuration and component configuration are not processed independently.
When a pipeline starts, any included component configuration [merges](https://docs.gitlab.com/yaml/includes.md#merge-method-for-include)
into the pipeline's configuration. If your pipeline and the component both contain configuration with the same name,
they can interact in unexpected ways.
