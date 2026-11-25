---
title: "Badges"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/badges
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12"
task: "Use Badges."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-badges-2.md
---

# Badges

> Source: https://docs.gitlab.com/user/project/badges · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Badges.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Badges are a unified way to present condensed pieces of information about your projects.
A badge consists of a small image and a URL that the image points to.
In GitLab, badges are displayed on the project overview page, below the project description.
You can use badges at the project and group level.

## Available badges

GitLab provides the following pipeline badges:

- Pipeline status badges
- Test coverage report badges
- Latest release badges

GitLab also supports adjusting badge style.

## Pipeline status badges

The pipeline status badge indicates the status of the latest pipeline in a project.
Depending on the status of your pipeline, the badge can have one of the following values:

- pending
- running
- passed
- failed
- skipped
- manual
- canceled
- unknown

You can access a pipeline status badge image by using the following link:

```plaintext
https://gitlab.example.com/<namespace>/<project>/badges/<branch>/pipeline.svg
```

### Display only non-skipped status

To make the pipeline status badge display only the last non-skipped status, use the ?ignore_skipped=true query parameter:

```plaintext
https://gitlab.example.com/<namespace>/<project>/badges/<branch>/pipeline.svg?ignore_skipped=true
```

## Test coverage report badges

The test coverage report badge indicates the percentage of code that is tested in a project.
The value is calculated based on the latest successful pipeline.

You can access a test coverage report badge image by using the following link:

```plaintext
https://gitlab.example.com/<namespace>/<project>/badges/<branch>/coverage.svg
```

You can define the regular expression for the [code coverage](https://docs.gitlab.com/ci/testing/code_coverage/coverage_reporting.md#configure-coverage-reporting)
that each job log is matched against.
This means that each job in the pipeline can have the test coverage percentage value defined.

To get the coverage report from a specific job, add the job=coverage_job_name parameter to the URL.
For example, you can use code similar to the following to add the test coverage report badge of the
coverage job to a Markdown file:

```markdown
![coverage](https://gitlab.example.com/<namespace>/<project>/badges/<branch>/coverage.svg?job=coverage)
```

## Test coverage limits and badge colors

The following table shows the default test coverage limits and badge colors:

| Test coverage | Percentage limits           | Badge color |
|---------------|-----------------------------|-------------|
| Good          | 95 up to and including 100% | <span style="color: #4c1">■</span> #4c1 |
| Acceptable    | 90 up to 95%                | <span style="color:#a3c51c"> ■</span> #a3c51c |
| Medium        | 75 up to 90%                | <span style="color: #dfb317">■</span> #dfb317 |
| Low           | 0 up to 75%                 | <span style="color: #e05d44">■</span> #e05d44 |
| Unknown       | No coverage                 | <span style="color: #9f9f9f">■</span> #9f9f9f |

> [!note]
> _Up to_ means up to, but not including, the upper bound.

## Change the default limits

You can override the default limits by passing the following query parameters in the coverage report badge URL:

| Query parameter  | Acceptable values                            | Default |
|------------------|----------------------------------------------|---------|
| min_good       | Any value between 3 and 100              | 95    |
| min_acceptable | Any value between 2 and min_good−1       | 90    |
| min_medium     | Any value between 1 and min_acceptable−1 | 75    |

For example:

```plaintext
https://gitlab.example.com/<namespace>/<project>/badges/<branch>/coverage.svg?min_good=98&min_acceptable=75
```

If you set an invalid boundary, GitLab automatically adjusts it to be valid. For example,
if you set min_good to 80 and min_acceptable to 85, GitLab sets min_acceptable
to 79 (min_good - 1) because the minimum acceptable value cannot be higher than
the minimum good value.
