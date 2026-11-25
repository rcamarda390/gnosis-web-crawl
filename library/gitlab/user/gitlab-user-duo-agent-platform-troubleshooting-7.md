---
title: "Troubleshooting the GitLab Duo Agent Platform: Troubleshooting in your IDE"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Troubleshooting the GitLab Duo Agent Platform: Troubleshooting in your IDE."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-troubleshooting.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-troubleshooting-6.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-troubleshooting-8.md
---

# Troubleshooting the GitLab Duo Agent Platform

> Source: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting the GitLab Duo Agent Platform: Troubleshooting in your IDE.

## Troubleshooting in your IDE

If you encounter an issue while working with the GitLab Duo Agent Platform in your IDE, start by
ensuring that GitLab Duo is on and that you are properly connected.

- You meet the GitLab Duo Agent Platform [prerequisites](by-subject/gitlab/user/gitlab-user-duo-agent-platform.md).
- Admin mode is [disabled](https://docs.gitlab.com/administration/settings/sign_in_restrictions.md#turn-off-admin-mode-for-your-session).
- Your project is in a [group namespace](by-subject/gitlab/user/gitlab-user-namespace.md).
- You have a [default GitLab Duo namespace](https://docs.gitlab.com/user/profile/preferences.md#namespace-resolution-in-your-local-environment)
  set or have a project open that has GitLab Duo access.

For further support, see the troubleshooting page for your extension and IDE:

- [GitLab for VS Code](https://docs.gitlab.com/editor_extensions/visual_studio_code/troubleshooting.md#gitlab-duo)
- [GitLab Duo plugin for JetBrains IDEs](https://docs.gitlab.com/editor_extensions/jetbrains_ide/jetbrains_troubleshooting.md)
- [GitLab for Visual Studio](https://docs.gitlab.com/editor_extensions/visual_studio/visual_studio_troubleshooting.md)

## Run the configuration diagnostic script

If you cannot identify the cause of a GitLab Duo Agent Platform issue from the related
feature documentation, run the diagnostic script to check your configuration.

The script checks the full configuration chain required for GitLab Duo Agent Platform features:

- License validity and plan.
- Instance-level GitLab Duo settings.
- CI/CD runners with the gitlab--duo tag.
- Namespace and project GitLab Duo settings.
- Foundational flows and their service accounts.
- Feature availability, such as Code Review Flow availability and automatic review settings.

> [!warning]
> This script reads configuration data only and does not modify any settings.
> The output may contain internal configuration details.
> Sanitize the output before sharing it with support.

Prerequisites:

- GitLab 18.8 or later

To run the diagnostic script in GitLab 19.0 or later:

- Run the built-in gitlab:duo:verify_setup [Rake task](https://docs.gitlab.com/administration/raketasks/_index.md).
  Replace <group/project> with the full path to the project, for example gitlab-org/gitlab.

  For example:

  ```shell
  sudo gitlab-rake "gitlab:duo:verify_setup[<group/project>]"
  ```

To run the diagnostic script in GitLab 18.8 to GitLab 18.11:

Linux package (Omnibus):

1. Download [verify_setup.rb](https://gitlab.com/gitlab-org/gitlab/-/raw/master/ee/lib/gitlab/duo/administration/verify_setup.rb).
1. Copy the verify_setup.rb file to your GitLab server.
1. Run the script.
   Replace <group/project> with the full path to the project, for example gitlab-org/gitlab.

   ```shell
   sudo gitlab-rails runner "load '/tmp/verify_setup.rb'; Gitlab::Duo::Administration::VerifySetup.new('<group/project>').execute"
   ```

Docker:

1. Download [verify_setup.rb](https://gitlab.com/gitlab-org/gitlab/-/raw/master/ee/lib/gitlab/duo/administration/verify_setup.rb).
1. Copy the verify_setup.rb file into the container.
1. Run the script.
   Replace <group/project> with the full path to the project, for example gitlab-org/gitlab.
