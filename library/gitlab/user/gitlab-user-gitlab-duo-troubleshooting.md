---
title: "Troubleshooting GitLab Duo"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/troubleshooting
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Troubleshooting GitLab Duo."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-troubleshooting-2.md
---

# Troubleshooting GitLab Duo

> Source: https://docs.gitlab.com/user/gitlab_duo/troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting GitLab Duo.

When working with GitLab Duo, you might encounter issues.

Start by [running a health check](https://docs.gitlab.com/administration/gitlab_duo/configure/_index.md#run-a-health-check-for-gitlab-duo)
to determine if your instance meets the requirements to use GitLab Duo.

For more information on troubleshooting GitLab Duo, see:

- [Troubleshooting Code Suggestions](https://docs.gitlab.com/user/project/repository/code_suggestions/troubleshooting.md).
- [GitLab Duo Chat troubleshooting](https://docs.gitlab.com/user/gitlab_duo_chat/troubleshooting.md).
- [Troubleshooting GitLab Duo Self-Hosted](https://docs.gitlab.com/administration/gitlab_duo_self_hosted/troubleshooting.md).

If the health check does not resolve your problem, review these troubleshooting steps.

## GitLab Duo features do not work on GitLab Self-Managed

In addition to [ensuring GitLab Duo features are turned on](by-subject/gitlab/user/gitlab-user-gitlab-duo-turn-on-off.md),
you can also do the following:

1. As administrator, run a health check for GitLab Duo.

In 17.5 and later:

   In GitLab 17.5 and later, you can use the UI to run health checks and download a detailed report that helps identify and troubleshoot issues.

In 17.4:

   In GitLab 17.4, you can run the health check Rake task to generate a detailed report that helps identify and troubleshoot issues.

   ```shell
   sudo gitlab-rails 'cloud_connector:health_check(root,report.json)'
   ```

In 17.3 and earlier:

   In GitLab 17.3 and earlier, you can download and run the health_check script to generate a detailed report that helps identify and troubleshoot issues.

   1. Download the health check script:

      ```shell
      wget https://gitlab.com/gitlab-org/gitlab/-/snippets/3734617/raw/main/health_check.rb
      ```

   1. Run the script using Rails Runner:

      ```shell
      gitlab-rails runner [full_path/to/health_check.rb] --debug --username [username] --output-file [report.txt]
      ```

      ```shell
      Usage: gitlab-rails runner full_path/to/health_check.rb
             --debug                Enable debug mode
             --output-file FILE     Write a report to FILE
             --username USERNAME    Provide a username to test seat assignments
             --skip [CHECK]         Skip specific check (options: access_data, token, license, host, features, end_to_end)
      ```

1. Verify that the GitLab instance can reach the [required GitLab.com endpoints](https://docs.gitlab.com/administration/gitlab_duo/configure/_index.md).
   You can use command-line tools such as curl to verify the connectivity.

   ```shell
   curl --verbose "https://cloud.gitlab.com"

   curl --verbose "https://customers.gitlab.com"
   ```

   If an HTTP/S proxy is configured for the GitLab instance, include the proxy parameter in the curl command.

## GitLab Duo features do not work on GitLab Self-Managed (cont. 1)

   ```shell
   # https proxy for curl
   curl --verbose --proxy "http://USERNAME:PASSWORD@example.com:8080" "https://cloud.gitlab.com"
   curl --verbose --proxy "http://USERNAME:PASSWORD@example.com:8080" "https://customers.gitlab.com"
   ```

1. Optional. If you are using a [proxy server](https://docs.gitlab.com/administration/gitlab_duo/configure/_index.md#allow-outbound-connections-from-the-gitlab-instance-to-gitlab-duo) between the GitLab
   application and the public internet,
   [disable DNS rebinding protection](https://docs.gitlab.com/security/webhooks.md#enforce-dns-rebinding-attack-protection).

1. [Manually synchronize subscription data](https://docs.gitlab.com/subscriptions/manage_subscription.md#manually-synchronize-subscription-data).
   - Verify that the GitLab instance [synchronizes your subscription data with GitLab](https://about.gitlab.com/pricing/licensing-faq/cloud-licensing/).
