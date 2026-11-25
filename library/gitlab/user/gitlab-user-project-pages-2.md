---
title: "GitLab Pages: Using GitLab Pages"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/pages
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Pages: Using GitLab Pages."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-pages.md
  - by-subject/gitlab/user/gitlab-user-project-pages-3.md
---

# GitLab Pages

> Source: https://docs.gitlab.com/user/project/pages · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Pages: Using GitLab Pages.

## Using GitLab Pages

To use GitLab Pages, you must create a project in GitLab to upload your website's
files to. These projects can be either public, internal, or private.

By default, GitLab deploys your website from a specific folder called public in your
repository.
You can also [set a custom folder to be deployed with Pages](https://docs.gitlab.com/user/project/introduction.md#customize-the-default-folder).
When you create a new project in GitLab, a [repository](by-subject/gitlab/user/gitlab-user-project-repository.md) becomes available automatically.

To deploy your site, GitLab uses its built-in tool called [GitLab CI/CD](by-subject/gitlab/general/gitlab-ci.md)
to build your site and publish it to the GitLab Pages server. The sequence of
scripts that GitLab CI/CD runs to accomplish this task is created from a file named
.gitlab-ci.yml, which you can [create and modify](https://docs.gitlab.com/user/project/getting_started/pages_from_scratch.md).
A user-defined job with pages: true property in the configuration file makes
GitLab aware that you're deploying a GitLab Pages website.

You can either use the GitLab [default domain for GitLab Pages websites](https://docs.gitlab.com/user/project/getting_started_part_one.md#gitlab-pages-default-domain-names),
*.gitlab.io, or your own domain (example.com). In that case, you
must be an administrator in your domain's registrar (or control panel) to set it up with Pages.

## Access to your Pages site

If you're using GitLab Pages default domain (.gitlab.io), your website is
automatically secure and available under HTTPS. If you're using your own custom
domain, you can optionally secure it with SSL/TLS certificates.

If you're using GitLab.com, your website is publicly available to the internet.
To restrict access to your website, turn on [GitLab Pages Access Control](https://docs.gitlab.com/user/project/pages_access_control.md).

If you're using a GitLab Self-Managed instance, your websites are published on your
own server, according to the [Pages settings](https://docs.gitlab.com/administration/pages/_index.md)
chosen by your sysadmin, who can make them public or internal.

## Maximum size of a Pages site

The maximum size of a Pages site depends on where your site is hosted:

- On GitLab.com, the maximum size is 1 GB.
  The maximum artifact size also limits the size of a site.
  For more information, see [GitLab Pages on GitLab.com](by-subject/gitlab/user/gitlab-user-gitlab-com.md).
- On GitLab Self-Managed and GitLab Dedicated, the default maximum size is 100 MiB.
  On GitLab Self-Managed, administrators can [change this limit](https://docs.gitlab.com/administration/pages/_index.md#configurable-limits).

## Pages examples

These GitLab Pages website examples can teach you advanced techniques to use
and adapt for your own needs:

- [Posting to your GitLab Pages blog from iOS](https://about.gitlab.com/blog/posting-to-your-gitlab-pages-blog-from-ios/).
- [GitLab CI: Run jobs sequentially, in parallel, or build a custom pipeline](https://about.gitlab.com/blog/basics-of-gitlab-ci-updated/).
- [GitLab CI: Deployment & environments](https://about.gitlab.com/blog/ci-deployment-and-environments/).
- [Building a new GitLab documentation site with Nanoc, GitLab CI, and GitLab Pages](https://about.gitlab.com/blog/building-a-new-gitlab-docs-site-with-nanoc-gitlab-ci-and-gitlab-pages/).
- [Publish code coverage reports with GitLab Pages](https://about.gitlab.com/blog/publish-code-coverage-report-with-gitlab-pages/).

## Administer GitLab Pages for GitLab Self-Managed instances

If you are running a GitLab Self-Managed instance,
[follow the administration steps](https://docs.gitlab.com/administration/pages/_index.md) to configure Pages.

<i class="fa-youtube-play" aria-hidden="true"></i> Watch a [video tutorial](https://www.youtube.com/watch?v=dD8c7WNcc6s) about how to get started with GitLab Pages administration.

### Configure GitLab Pages in a Helm Chart (Kubernetes) instance

To configure GitLab Pages on instances deployed with Helm chart (Kubernetes), use either:

- [The gitlab-pages subchart](https://docs.gitlab.com/charts/charts/gitlab/gitlab-pages/).
- [An external GitLab Pages instance](https://docs.gitlab.com/charts/advanced/external-gitlab-pages/).
