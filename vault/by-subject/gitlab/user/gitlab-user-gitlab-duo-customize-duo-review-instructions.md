---
title: "Customize review instructions for GitLab Duo"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/customize_duo/review_instructions
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Customize review instructions for GitLab Duo."
relates_to: ["gitlab-user-gitlab-duo-customize-duo-review-instructions-2"]
---

# Customize review instructions for GitLab Duo

> Source: https://docs.gitlab.com/user/gitlab_duo/customize_duo/review_instructions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Customize review instructions for GitLab Duo.

{{< details >}}

- Tier: Premium, Ultimate
- Add-on: GitLab Duo Enterprise
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/545136) in GitLab 18.2 as a [beta](../../../policy/development_stages_support.md#beta) [with a feature flag](../../../administration/feature_flags/_index.md) named `duo_code_review_custom_instructions`. Disabled by default.
- Feature flag `duo_code_review_custom_instructions` [enabled by default](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/199802) in GitLab 18.3.
- Feature flag `duo_code_review_custom_instructions` [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/202262) in GitLab 18.4.
- Union patterns (for example, `{rb,ts}`) in `fileFilters` [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/237952) in GitLab 19.1.

{{< /history >}}

Create custom review instructions to provide standards for GitLab Duo to reference when reviewing merge requests.

For example, you can guide GitLab Duo to focus on Ruby style conventions for Ruby files, and Go style
conventions for Go files.

> [!note]
> Custom review instructions are guidance for the AI reviewer, not enforced policies.
> GitLab Duo uses them as context to shape its review, but cannot guarantee every instruction
> is applied in every case. Do not rely on custom instructions for security controls,
> compliance obligations, or other requirements where consistent enforcement is needed.

GitLab Duo appends your custom review instructions to its standard review criteria,
instead of replacing them.

GitLab Duo Code Review supports custom review instructions for a project, group, or instance.

## Configure custom review instructions for a project

To configure custom merge request review instructions:

1. In the root of your repository, create a `.gitlab/duo` directory if one doesn't already exist.
1. In the `.gitlab/duo` directory, create a file named `mr-review-instructions.yaml`.
1. Add your custom instructions using the following format:

   ```yaml
   instructions:
     - name: <instruction_group_name>
       fileFilters:
         - <glob_pattern_1>
         - <glob_pattern_2>
         - !<exclude_pattern>  # Exclude files matching this pattern
       instructions: |
         <your_custom_review_instructions>
   ```

   The `fileFilters` section is optional. Use glob patterns in this section to target the instruction
   to specific files. If you omit `fileFilters` or leave it empty, GitLab Duo applies the
   instruction to every file in the merge request.

   For example:
