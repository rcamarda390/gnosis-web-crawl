---
title: "Automate storage management: Generate job artifacts"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/storage_management_automation
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Automate storage management: Generate job artifacts."
relates_to:
  - by-subject/gitlab/user/gitlab-user-storage-management-automation.md
  - by-subject/gitlab/user/gitlab-user-storage-management-automation-13.md
  - by-subject/gitlab/user/gitlab-user-storage-management-automation-15.md
---

# Automate storage management

> Source: https://docs.gitlab.com/user/storage_management_automation · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate storage management: Generate job artifacts.

## Generate job artifacts

Create a test project to generate fake artifact blobs using CI/CD job matrix builds. Add a CI/CD pipeline to generate artifacts on a daily basis

1. Create a new project.
1. Add the following snippet to .gitlab-ci.yml to include the job artifact generator configuration.

   ```yaml
   include:
       - remote: https://gitlab.com/gitlab-da/use-cases/efficiency/job-artifact-generator/-/raw/main/.gitlab-ci.yml
   ```

1. [Configure pipeline schedules](https://docs.gitlab.com/ci/pipelines/schedules.md#create-a-pipeline-schedule).
1. [Trigger the pipeline manually](https://docs.gitlab.com/ci/pipelines/schedules.md#run-manually).

Alternatively, reduce the 86 MB daily generated MB to different values in the MB_COUNT variable.

```yaml
include:
    - remote: https://gitlab.com/gitlab-da/use-cases/efficiency/job-artifact-generator/-/raw/main/.gitlab-ci.yml

generator:
    parallel:
        matrix:
            - MB_COUNT: [1, 5, 10, 20, 50]

```

For more information, see the [Job Artifact Generator README](https://gitlab.com/gitlab-da/use-cases/efficiency/job-artifact-generator), with an [example group](https://gitlab.com/gitlab-da/playground/artifact-gen-group).

## Generate job artifacts with expiry

The project CI/CD configuration specifies job definitions in:

- The main .gitlab-ci.yml configuration file.
- The artifacts:expire_in setting.
- Project files and templates.

To test the analysis scripts, the [gen-job-artifacts-expiry-included-jobs](https://gitlab.com/gitlab-da/playground/artifact-gen-group/gen-job-artifacts-expiry-included-jobs) project provides an example configuration.

```yaml
# .gitlab-ci.yml
include:
    - include_jobs.yml

default:
  artifacts:
      paths:
          - '*.txt'

.gen-tmpl:
    script:
        - dd if=/dev/urandom of=${$MB_COUNT}.txt bs=1048576 count=${$MB_COUNT}

generator:
    extends: [.gen-tmpl]
    parallel:
        matrix:
            - MB_COUNT: [1, 5, 10, 20, 50]
    artifacts:
        untracked: false
        when: on_success
        expire_in: 30 days

# include_jobs.yml
.includeme:
    script:
        - dd if=/dev/urandom of=1.txt bs=1048576 count=1

included-job10:
    script:
        - echo "Servus"
        - !reference [.includeme, script]
    artifacts:
        untracked: false
        when: on_success
        expire_in: 10 days

included-job1:
    script:
        - echo "Gruezi"
        - !reference [.includeme, script]
    artifacts:
        untracked: false
        when: on_success
        expire_in: 1 days

included-job30:
    script:
        - echo "Grias di"
        - !reference [.includeme, script]
    artifacts:
        untracked: false
        when: on_success
        expire_in: 30 days
```

## Generate container images

The example group [container-package-gen-group](https://gitlab.com/gitlab-da/playground/container-package-gen-group) provides projects that:

- Use a base image in Dockerfile to build a new image.
- Include the Docker.gitlab-ci.yml template to build images on GitLab.com.
- Configure pipeline schedules to generate new images daily.

Example projects available to fork:

- [docker-alpine-generator](https://gitlab.com/gitlab-da/playground/container-package-gen-group/docker-alpine-generator)
- [docker-python-generator](https://gitlab.com/gitlab-da/playground/container-package-gen-group/docker-python-generator)
