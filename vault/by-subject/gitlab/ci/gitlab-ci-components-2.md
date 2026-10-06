---
title: "CI/CD components: Directory structure"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/components
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD components: Directory structure."
relates_to: ["gitlab-ci-components", "gitlab-ci-components-3"]
---

# CI/CD components

> Source: https://docs.gitlab.com/ci/components · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD components: Directory structure.

## Directory structure

The repository must contain:

- A `README.md` Markdown file documenting the details of all the components in the repository.
- A top level `templates/` directory that contains all the component configurations.
  In this directory, you can:
  - Use single files ending in `.yml` for each component, like `templates/secret-detection.yml`.
  - Create subdirectories with a `template.yml` for each component,
    like `templates/secret-detection/template.yml`. Only the `template.yml` file is used by other projects
    using the component. Other files in these directories are not released with the component,
    but can be used for things like tests or building container images.

Component filenames and subdirectory names can contain letters, numbers, underscores (`_`), hyphens (`-`), and periods (`.`).
For example, `templates/secret-detection.enterprise.yml` and `templates/secret-detection.enterprise/template.yml` are valid component filenames.

> [!note]
> Optionally, each component can also have its own `README.md` file that provides more detailed information, and can be linked from the top-level `README.md` file. This helps to provide a better overview of your component project and how to use it.

You should also:

- Configure the project's `.gitlab-ci.yml` to [test the components](#test-the-component)
  and [release new versions](#publish-a-new-release).
- Add a `LICENSE.md` file with a license of your choice that covers the usage of your component.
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

  - The `my-component` component's configuration is defined in a single file.
  - The `my-other-component` component's configuration contains multiple files in a directory.
    Only the `template.yml` file can be used by other projects using the component.
