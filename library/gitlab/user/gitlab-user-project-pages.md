---
title: "GitLab Pages"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/pages
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Pages."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-pages-2.md
---

# GitLab Pages

> Source: https://docs.gitlab.com/user/project/pages · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Pages.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

GitLab Pages publishes static websites directly from a repository in GitLab.
To publish a site, see Getting started.

These websites:

- Deploy automatically with GitLab CI/CD pipelines.
- Support any static site generator (like Hugo, Jekyll, or Gatsby) or plain HTML, CSS, JavaScript, and Wasm.
- On GitLab.com, run on GitLab-provided infrastructure at no additional cost.
- Connect with custom domains and SSL/TLS certificates.
- Control access through built-in authentication.
- Scale reliably for personal, business, or project documentation sites.

Dynamic server-side processing (like .php and .asp) is not supported.
For more information, see [Static vs dynamic websites](https://about.gitlab.com/blog/ssg-overview-gitlab-pages-part-1-dynamic-x-static/).

## Getting started

To create a GitLab Pages website:

| Document                                                                             | Description                                                                                  |
|--------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| [Use the GitLab UI to create a .gitlab-ci.yml](https://docs.gitlab.com/user/project/getting_started/pages_ui.md)        | Add a Pages site to an existing project. Use the UI to set up a .gitlab-ci.yml.            |
| [Create a .gitlab-ci.yml file from scratch](https://docs.gitlab.com/user/project/getting_started/pages_from_scratch.md) | Add a Pages site to an existing project. Learn how to create and configure your own CI file. |
| [Use a .gitlab-ci.yml template](https://docs.gitlab.com/user/project/getting_started/pages_ci_cd_template.md)           | Add a Pages site to an existing project. Use a pre-populated CI template file.               |
| [Fork a sample project](https://docs.gitlab.com/user/project/getting_started/pages_forked_sample_project.md)              | Create a new project with Pages already configured by forking a sample project.              |
| [Use a project template](https://docs.gitlab.com/user/project/getting_started/pages_new_project_template.md)              | Create a new project with Pages already configured by using a template.                      |

To update a GitLab Pages website:

## Getting started (cont. 1)

| Document | Description |
|----------|-------------|
| [GitLab Pages domain names, URLs, and base URLs](https://docs.gitlab.com/user/project/getting_started_part_one.md) | Learn about GitLab Pages default domains. |
| [Explore GitLab Pages](https://docs.gitlab.com/user/project/introduction.md) | Requirements, technical aspects, specific GitLab CI/CD configuration options, Access Control, custom 404 pages, limitations, and FAQ. |
| [Custom domains and SSL/TLS Certificates](https://docs.gitlab.com/user/project/custom_domains_ssl_tls_certification/_index.md) | Custom domains and subdomains, DNS records, and SSL/TLS certificates. |
| [Let's Encrypt integration](https://docs.gitlab.com/user/project/custom_domains_ssl_tls_certification/lets_encrypt_integration.md) | Secure your Pages sites with Let's Encrypt certificates, which are automatically obtained and renewed by GitLab. |
| [Redirects](https://docs.gitlab.com/user/project/redirects.md) | Set up HTTP redirects to forward one page to another. |

For more information, see:

| Document | Description |
|----------|-------------|
| [Static vs dynamic websites](https://about.gitlab.com/blog/ssg-overview-gitlab-pages-part-1-dynamic-x-static/) | Static versus dynamic site overview. |
| [Modern static site generators](https://about.gitlab.com/blog/ssg-overview-gitlab-pages-part-2/) | SSG overview. |
| [Build any SSG site with GitLab Pages](https://about.gitlab.com/blog/ssg-overview-gitlab-pages-part-3-examples-ci/) | Use SSGs for GitLab Pages. |
