---
title: "CI/CD YAML syntax reference: pages"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: pages."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-40.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-42.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: pages.

## pages

Use pages to define a [GitLab Pages](by-subject/gitlab/user/gitlab-user-project-pages.md) job that
uploads static content to GitLab. The content is then published as a website.

You must:

- Define pages: true to publish a directory named public
- Alternatively, define pages.publish if you want to use a different content directory.
- Have a non-empty index.html file in the root of the content directory.

Keyword type: Job keyword or Job name (deprecated). You can use it only as part of a job.

Supported values:

- A boolean. Uses the default configuration when set to true
- A hash of configuration options, see the following sections for details.

Example of pages:

```yaml
create-pages:
  stage: deploy
  script:
    - mv my-html-content public
  pages: true  # specifies that this is a Pages job and publishes the default public directory
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
  environment: production
```

This example renames the my-html-content/ directory to public/.
This directory is exported as an artifact and published with GitLab Pages.

Example using a configuration hash:

```yaml
create-pages:
  stage: deploy
  script:
    - echo "nothing to do here"
  pages:  # specifies that this is a Pages job and publishes the default public directory
    publish: my-html-content
    expire_in: "1 week"
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
  environment: production
```

This example does not move the directory, but uses the publish property directly.
It also configures the pages deployment to be unpublished after a week.

Additional details:

- Using pages as a job name [is deprecated](https://docs.gitlab.com/ci/deprecated_keywords.md#publish-keyword-and-pages-job-name-for-gitlab-pages).
- To use pages as a job name without triggering a Pages deployment, set the pages property to false

#### pages.publish

## pages (cont. 1)

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/issues/500000) to allow variables when passed to publish property in GitLab 17.9.
- [Moved](https://gitlab.com/gitlab-org/gitlab/-/issues/428018) the publish property under the pages keyword in GitLab 17.9.
- [Appended](https://gitlab.com/gitlab-org/gitlab/-/issues/428018) the pages.publish path automatically to artifacts:paths in GitLab 17.10.

Use pages.publish to configure the content directory of a pages job.

Keyword type: Job keyword. You can use it only as part of a pages job.

Supported values: A path to a directory containing the Pages content.
In [GitLab 17.10 and later](https://gitlab.com/gitlab-org/gitlab/-/issues/428018),
if not specified, the default public directory is used and if specified,
this path is automatically appended to artifacts:paths.

Example of pages.publish:

```yaml
create-pages:
  stage: deploy
  script:
    - npx @11ty/eleventy --input=path/to/eleventy/root --output=dist
  pages:
    publish: dist  # this path is automatically appended to artifacts:paths
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
  environment: production
```

This example uses [Eleventy](https://www.11ty.dev) to generate a static website and
output the generated HTML files into the dist/ directory. This directory is exported
as an artifact and published with GitLab Pages.

It is also possible to use variables in the pages.publish field. For example:

```yaml
create-pages:
  stage: deploy
  script:
    - mkdir -p $CUSTOM_FOLDER/$CUSTOM_PATH
    - cp -r public $CUSTOM_FOLDER/$CUSTOM_SUBFOLDER
  pages:
    publish: $CUSTOM_FOLDER/$CUSTOM_SUBFOLDER  # this path is automatically appended to artifacts:paths
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
  variables:
    CUSTOM_FOLDER: "custom_folder"
    CUSTOM_SUBFOLDER: "custom_subfolder"
```

The publish path specified must be relative to the build root.

Additional details:
