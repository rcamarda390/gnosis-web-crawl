---
title: "CI/CD YAML syntax reference: coverage"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: coverage."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-24.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-26.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: coverage.

## coverage

Use coverage with a custom regular expression to configure how code coverage
is extracted from the job output. GitLab displays the matched percentage in the
MR widget, pipeline job list, and analytics graphs.

Supported values:

- An RE2 regular expression. Must start and end with /. Must match the coverage number.
  May match surrounding text as well, so you don't need to use a regular expression character group
  to capture the exact number.
  Use a capturing group to select the coverage percentage when the matched line contains other numbers.

Example of coverage:

```yaml
job1:
  script: rspec
  coverage: '/Code coverage: \d+(?:\.\d+)?/'
```

In this example:

1. GitLab checks the job log for a match with the regular expression. A line
   like Code coverage: 67.89% of lines covered matches.
1. GitLab then checks the matched fragment against \d+(?:\.\d+)? to extract
   the number. The sample regex matches 67.89.

Additional details:

- If there is more than one matched line in the job output, the last line is used.
- If there are multiple matches in a single line, the last match is used.
- If the regular expression uses capturing groups, the last matched capture is used as the fragment.
- If there are multiple coverage numbers in the matched fragment, the first number is used.
- Leading zeros are removed.
- Coverage output from [child pipelines](https://docs.gitlab.com/pipelines/downstream_pipelines.md#parent-child-pipelines)
  is not recorded. See [issue 280818](https://gitlab.com/gitlab-org/gitlab/-/issues/280818).
- To display line-by-line diff annotations in the MR diff, configure
  [artifacts:reports:coverage_report](https://docs.gitlab.com/ci/artifacts_reports.md#artifactsreportscoverage_report)
  separately. Configuring one does not enable the other.

Related topics:

- [Coverage regex patterns](https://docs.gitlab.com/testing/code_coverage/coverage_reporting.md#coverage-regex-patterns)
- [Coverage visualization](https://docs.gitlab.com/testing/code_coverage/coverage_visualization.md)

## dast_configuration

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Use the dast_configuration keyword to specify a site profile and scanner profile to be used in a
CI/CD configuration. Both profiles must first have been created in the project. The job's stage must
be dast.

Keyword type: Job keyword. You can use only as part of a job.

Supported values: One each of site_profile and scanner_profile.

- Use site_profile to specify the site profile to be used in the job.
- Use scanner_profile to specify the scanner profile to be used in the job.

Example of dast_configuration:

```yaml
stages:
  - build
  - dast

include:
  - template: DAST.gitlab-ci.yml

dast:
  dast_configuration:
    site_profile: "Example Co"
    scanner_profile: "Quick Passive Test"
```

In this example, the dast job extends the dast configuration added with the include keyword
to select a specific site profile and scanner profile.

Additional details:

- Settings contained in either a site profile or scanner profile take precedence over those
  contained in the DAST template.

Related topics:

- [Site profile](https://docs.gitlab.com/user/application_security/dast/profiles.md#site-profile).
- [Scanner profile](https://docs.gitlab.com/user/application_security/dast/profiles.md#scanner-profile).
