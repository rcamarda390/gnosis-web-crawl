---
title: "Test with GitLab CI/CD"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/testing
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Test with GitLab CI/CD."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-testing-2.md
---

# Test with GitLab CI/CD

> Source: https://docs.gitlab.com/ci/testing · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Test with GitLab CI/CD.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Use GitLab CI/CD to test changes in feature branches. You can display test reports and
link to important information directly in [merge requests](by-subject/gitlab/user/gitlab-user-project-merge-requests.md).

## Testing and quality reports

You can generate the following reports:

| Feature                                                                                 | Description |
| --------------------------------------------------------------------------------------- | ----------- |
| [Accessibility testing](https://docs.gitlab.com/ci/accessibility_testing.md)                                       | Detect accessibility violations for changed pages. |
| [Browser performance testing](https://docs.gitlab.com/ci/browser_performance_testing.md)                           | Measure browser performance impact of code changes. |
| [Code coverage](https://docs.gitlab.com/ci/code_coverage/_index.md)                                                | View test coverage results, line-by-line coverage in diffs, and overall metrics. |
| [Code quality](https://docs.gitlab.com/ci/code_quality.md)                                                         | Analyze source code quality with Code Climate. |
| [Display arbitrary job artifacts](by-subject/gitlab/ci/gitlab-ci-yaml.md)                 | Link to selected job artifacts using artifacts:expose_as. |
| [Fail fast testing](https://docs.gitlab.com/ci/fail_fast_testing.md)                                               | Stop pipelines early when RSpec tests fail. |
| [License scanning](https://docs.gitlab.com/user/compliance/license_scanning_of_cyclonedx_files/_index.md) | Scan and manage dependency licenses. |
| [Load performance testing](https://docs.gitlab.com/ci/load_performance_testing.md)                                 | Measure server performance impact of code changes. |
| [Metrics reports](https://docs.gitlab.com/ci/metrics_reports.md)                                                   | Track custom metrics like memory usage and performance. |
| [Unit test reports](https://docs.gitlab.com/ci/unit_test_reports.md)                                               | View test results and identify failures without checking job logs. |

## Baseline pipeline selection

Accessibility, Code Quality, license scanning, metrics, and unit test reports in merge requests
compare source branch results with a baseline pipeline on the target branch.
GitLab identifies the baseline pipeline using this process:

1. Checks for a pipeline on the target branch that matches these commit SHAs, in order:
   1. The target branch tip at the time the
      [merged results pipeline](https://docs.gitlab.com/pipelines/merged_results_pipelines.md)
      was created.
      This SHA is available only for merged results pipelines.
   1. The merge-base commit (the common ancestor of the source and target branches).
   1. The start commit of the merge request diff.
1. Selects the most recently created pipeline (by pipeline ID) for the first SHA
   that has a matching pipeline.

The baseline pipeline selection:

- Does not filter by pipeline status.
  A pipeline in any state, including running or failed, can be selected as the baseline.
- Does not check whether the baseline pipeline has report artifacts.

The type of pipeline affects which commit SHA is matched first:

- Merged results pipelines: The baseline is typically the latest pipeline at the target branch tip
  when the merged results pipeline was created.
- [Merge request pipelines](https://docs.gitlab.com/pipelines/merge_request_pipelines.md) and branch pipelines:
  The baseline is typically the latest pipeline on the target branch at the merge-base commit.

To ensure a baseline is always available for comparison:

- Run pipelines on your target branch that produce the report artifacts you want to compare.
- If you use merge request pipelines or branch pipelines,
  ensure the merge-base commit has a pipeline on the target branch.
