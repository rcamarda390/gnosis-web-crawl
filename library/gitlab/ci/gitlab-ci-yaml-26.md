---
title: "CI/CD YAML syntax reference: dependencies"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: dependencies."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-25.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-27.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: dependencies.

## dependencies

Use the dependencies keyword to define a list of specific jobs to fetch artifacts
from. The specified jobs must all be in earlier stages. You can also set a job to download no artifacts at all.

When dependencies is not defined in a job, all jobs in earlier stages are considered dependent
and the job fetches all artifacts from those jobs.

To fetch artifacts from a job in the same stage, you must use needs:artifacts.
You should not combine dependencies with needs in the same job.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- The names of jobs to fetch artifacts from.
- An empty array ([]), to configure the job to not download any artifacts.

Example of dependencies:

```yaml
build mac:
  stage: build
  script: make build:mac
  artifacts:
    paths:
      - binaries/

build linux:
  stage: build
  script: make build:linux
  artifacts:
    paths:
      - binaries/

test mac:
  stage: test
  script: make test:mac
  dependencies:
    - build mac

test linux:
  stage: test
  script: make test:linux
  dependencies:
    - build linux

deploy:
  stage: deploy
  script: make deploy
  environment: production
```

In this example, two jobs have artifacts: build mac and build linux. When test mac is executed,
the artifacts from build mac are downloaded and extracted in the context of the build.
The same thing happens for test linux and artifacts from build linux.

The deploy job downloads artifacts from all previous jobs because of
the stage precedence.

Additional details:

- If the earlier job does not generate artifacts, or is a manual job that didn't run,
  the dependent job still runs and does not generate an error.
- If the artifacts of a dependent job are expired or
  [deleted](https://docs.gitlab.com/jobs/job_artifacts.md#delete-job-log-and-artifacts), then the job fails.

## description

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/16481) in GitLab 19.6.

Use description to add a short text that explains the purpose of a job.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- A string of 128 characters or fewer.

Example of description:

```yaml
rspec:
  script: bundle exec rspec
  description: Unit tests for the application

rubocop:
  script: bundle exec rubocop
  description: Static code analysis
```

Additional details:

- If the description is empty or contains only whitespace, GitLab ignores it.
- GitLab does not expand CI/CD variables in the description.
- The description is stored with the job configuration. It is no longer available
  after the pipeline is archived.
