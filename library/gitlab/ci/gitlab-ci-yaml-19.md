---
title: "CI/CD YAML syntax reference: artifacts (cont. 4)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: artifacts (cont. 4)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-18.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-20.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: artifacts (cont. 4).

## artifacts (cont. 4)

- You can use expose_as only once per job, with a maximum of 10 jobs per merge request.
- Glob patterns are not supported.
- Artifacts are always sent to GitLab. They are displayed in the UI unless artifacts:paths values:
  - Use [CI/CD variables](by-subject/gitlab/ci/gitlab-ci-variables.md).
  - Define a directory, but do not end with /. For example, directory/ works with artifacts:expose_as,
    but directory does not.
- If artifacts:paths only includes a single file, the link opens the file directly.
  In all other cases, the link opens the [artifacts browser](https://docs.gitlab.com/jobs/job_artifacts.md#download-job-artifacts).
- Linked files are downloaded by default.
  If [GitLab Pages](https://docs.gitlab.com/administration/pages/_index.md) is enabled, you can preview some artifacts file extensions directly in your browser.
  See [Browse the contents of the artifacts archive](https://docs.gitlab.com/jobs/job_artifacts.md#browse-the-contents-of-the-artifacts-archive) for details.

Related topics:

- [Expose job artifacts in the merge request UI](https://docs.gitlab.com/jobs/job_artifacts.md#link-to-job-artifacts-in-the-merge-request-ui).

#### artifacts:name

Use the artifacts:name keyword to define the name of the created artifacts
archive. You can specify a unique name for every archive.

If not defined, the default name is artifacts, which becomes artifacts.zip when downloaded.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

- The name of the artifacts archive. CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).
  Must be combined with artifacts:paths.

Example of artifacts:name:

To create an archive with a name of the current job:

```yaml
job:
  artifacts:
    name: "job1-artifacts-file"
    paths:
      - binaries/
```

Related topics:

- [Use CI/CD variables to define the artifacts configuration](https://docs.gitlab.com/jobs/job_artifacts.md#with-variable-expansion)

#### artifacts:public

## artifacts (cont. 5)

> [!note]
> artifacts:public is now superseded by artifacts:access which
> has more options.

Use artifacts:public to control whether job artifacts in public pipelines are available for download
with the GitLab UI and API by anonymous users, or Guest and Reporter roles.

> [!warning]
> This option only affects GitLab UI and API access. CI/CD jobs using job tokens
> could still access artifacts with the runner API, regardless of this setting. To restrict
> job token access, configure your project's [CI/CD visibility settings](by-subject/gitlab/user/gitlab-user-project-settings.md)
> to Only project members.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

- true (default): Artifacts in a job in public pipelines are available for download by anyone,
  including anonymous users, or Guest and Reporter roles.
- false: Artifacts in the job are only available for download by users with the Developer, Maintainer, or Owner role.

Example of artifacts:public:

```yaml
job:
  artifacts:
    public: false
```

#### artifacts:access

- maintainer option [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/454398) in GitLab 18.4.

Use artifacts:access to determine who can access the job artifacts from the GitLab UI
or API. This option does not prevent you from forwarding artifacts to downstream pipelines.

You cannot use artifacts:public and artifacts:access in the same job.

> [!warning]
> This option only affects GitLab UI and API access. CI/CD jobs using job tokens
> could still access artifacts with the runner API, regardless of this setting. To restrict
> job token access, configure your project's [CI/CD visibility settings](by-subject/gitlab/user/gitlab-user-project-settings.md)
> to Only project members.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:
