---
title: "Requirements management: Allow requirements to be satisfied from a CI job"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/requirements
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Requirements management: Allow requirements to be satisfied from a CI job."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-requirements.md
  - by-subject/gitlab/user/gitlab-user-project-requirements-3.md
---

# Requirements management

> Source: https://docs.gitlab.com/user/project/requirements · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Requirements management: Allow requirements to be satisfied from a CI job.

## Allow requirements to be satisfied from a CI job

GitLab supports [requirements test reports](https://docs.gitlab.com/ci/yaml/artifacts_reports.md#artifactsreportsrequirements) now.
You can add a job to your CI pipeline that, when triggered, marks all existing
requirements as Satisfied (you may manually satisfy a requirement in the edit form edit a requirement).

## Add the manual job to CI

To configure your CI to mark requirements as Satisfied when the manual job is
triggered, add the code below to your .gitlab-ci.yml file.

```yaml
requirements_confirmation:
  when: manual
  allow_failure: false
  script:
    - mkdir tmp
    - echo "{\"*\":\"passed\"}" > tmp/requirements.json
  artifacts:
    reports:
      requirements: tmp/requirements.json
```

This definition adds a manually-triggered (when: manual) job to the CI
pipeline. It's blocking (allow_failure: false), but it's up to you what
conditions you use for triggering the CI job. Also, you can use any existing CI job
to mark all requirements as satisfied, as long as the requirements.json
artifact is generated and uploaded by the CI job.

When you manually trigger this job, the requirements.json file containing
{"*":"passed"} is uploaded as an artifact to the server. On the server side,
the requirement report is checked for the "all passed" record
({"*":"passed"}), and on success, it marks all existing open requirements as
Satisfied.

#### Specifying individual requirements

It is possible to specify individual requirements and their statuses.

If the following requirements exist:

- REQ-1 (with IID 1)
- REQ-2 (with IID 2)
- REQ-3 (with IID 3)

It is possible to specify that the first requirement passed, and the second failed.
Valid values are "passed" and "failed".
By omitting a requirement IID (in this case REQ-3's IID 3), no result is noted.

```yaml
requirements_confirmation:
  when: manual
  allow_failure: false
  script:
    - mkdir tmp
    - echo "{\"1\":\"passed\", \"2\":\"failed\"}" > tmp/requirements.json
  artifacts:
    reports:
      requirements: tmp/requirements.json
```

## Add the manual job to CI conditionally

To configure your CI to include the manual job only when there are some open
requirements, add a rule which checks CI_HAS_OPEN_REQUIREMENTS CI/CD variable.

```yaml
requirements_confirmation:
  rules:
    - if: '$CI_HAS_OPEN_REQUIREMENTS == "true"'
      when: manual
    - when: never
  allow_failure: false
  script:
    - mkdir tmp
    - echo "{\"*\":\"passed\"}" > tmp/requirements.json
  artifacts:
    reports:
      requirements: tmp/requirements.json
```

Because requirements and [test cases](https://docs.gitlab.com/ci/test_cases/_index.md) are being
[migrated to work items](https://gitlab.com/groups/gitlab-org/-/epics/5171), if you have enabled work items
in a project, you must replace requirements in the previous config with requirements_v2:

```yaml
      requirements_v2: tmp/requirements.json
```

## Import requirements from a CSV file

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

You must have the Planner, Reporter, Developer, Maintainer, or Owner role.

You can import requirements to a project by uploading a [CSV file](https://en.wikipedia.org/wiki/Comma-separated_values)
with the columns title and description.

After the import, the user uploading the CSV file is set as the author of the imported requirements.

## Import the file

Before you import your file:

- Consider importing a test file containing only a few requirements. There is no way to undo a large
  import without using the GitLab API.
- Ensure your CSV file meets the file format requirements.

To import requirements:

1. In a project, go to >.
   - For a project with requirements, in the
     upper-right corner, select the vertical ellipsis ,
     then select .
   - For a project without requirements, in the middle of the page, select.
1. Select the file and select.

The file is processed in the background and a notification email is sent
to you after the import is complete.
