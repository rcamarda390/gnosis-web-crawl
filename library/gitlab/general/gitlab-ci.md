---
title: "Get started with GitLab CI/CD"
category: general
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Get started with GitLab CI/CD."
relates_to:
  - by-subject/gitlab/general/gitlab-ci-2.md
---

# Get started with GitLab CI/CD

> Source: https://docs.gitlab.com/ci · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Get started with GitLab CI/CD.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

CI/CD is a continuous method of software development, where you continuously build,
test, deploy, and monitor iterative code changes.

This iterative process helps reduce the chance that you develop new code based on
buggy or failed previous versions. GitLab CI/CD can catch bugs early in the development cycle,
and help ensure that the code deployed to production complies with your established code standards.

This process is part of a larger workflow:

GitLab DevSecOps lifecycle with stages for Plan, Create, Verify, Secure, Release, and Monitor.

## Step 1: Configure your pipeline

To use GitLab CI/CD, add a .gitlab-ci.yml file to the root of your project.
The .gitlab-ci.yml file defines the stages, jobs, and scripts that make up your CI/CD
pipeline, including variables, job dependencies, and when and how each job runs.

By default, the filename must be .gitlab-ci.yml. Filenames are case-sensitive.
You can also use a custom filename.

Pipelines are made up of stages and jobs:

- Stages define the order of execution. Typical stages might be build, test, and deploy.
- Jobs specify the tasks to be performed in each stage. For example, a job can compile or test code.

For example, a .gitlab-ci.yml file with a build stage and a test stage might look like this:

```yaml
stages:
  - build
  - test

build-job:
  stage: build
  script:
    - echo "Compiling the code..."
test-job:
  stage: test
  script:
    - echo "Running tests..."
```

GitLab creates a pipeline each time it's triggered, for example, by a commit, a merge
request, on a schedule, or when you manually run one. A runner then executes the
pipeline's jobs. In your pipeline, you can integrate with a wide range of tools and platforms.

For more information, see:

- [Tutorial: Create and run your first GitLab CI/CD pipeline](https://docs.gitlab.com/quick_start/_index.md#create-a-gitlab-ciyml-file)
- [Specify a custom CI/CD configuration file](https://docs.gitlab.com/pipelines/settings.md#specify-a-custom-cicd-configuration-file)
- [Pipelines](by-subject/gitlab/ci/gitlab-ci-pipelines.md)

## Step 2: Find or create runners

Runners are the agents that run your jobs. These agents can run on physical machines or virtual instances.
In your .gitlab-ci.yml file, you can specify a container image you want to use when running the job.
The runner loads the image, clones your project, and runs the job either locally or in the container.

If you use GitLab.com, runners on Linux, Windows, and macOS are already available for use.
If needed, you can also register your own runners.

If you don't use GitLab.com, you can:

- Register runners or use runners already registered for your GitLab Self-Managed instance.
- Create a runner on your local machine.

For more information, see:

- [Create, register, and run your own project runner](https://docs.gitlab.com/tutorials/create_register_first_runner/_index.md)

## Step 3: Use CI/CD variables and expressions

GitLab CI/CD variables are key-value pairs you use to store and pass configuration settings
and sensitive information, like passwords or API keys, to jobs in a pipeline.

GitLab CI/CD expressions allow you to inject data dynamically into your pipeline configuration.
The data available depends on the expression context.
For example, the inputs context allows you to access information passed into the
configuration file from a parent file or when a pipeline is run.
