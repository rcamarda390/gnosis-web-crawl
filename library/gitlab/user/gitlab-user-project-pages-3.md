---
title: "GitLab Pages: Security for GitLab Pages"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/pages
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Pages: Security for GitLab Pages."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-pages.md
  - by-subject/gitlab/user/gitlab-user-project-pages-2.md
  - by-subject/gitlab/user/gitlab-user-project-pages-4.md
---

# GitLab Pages

> Source: https://docs.gitlab.com/user/project/pages · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Pages: Security for GitLab Pages.

## Security for GitLab Pages

### Namespaces that contain .

If your username is example, your GitLab Pages website is located at example.gitlab.io.
GitLab allows usernames to contain a ., so a user named bar.example could create
a GitLab Pages website bar.example.gitlab.io that effectively is a subdomain of your
example.gitlab.io website. Be careful if you use JavaScript to set cookies for your website.
The safe way to manually set cookies with JavaScript is to not specify the domain at all:

```javascript
// Safe: This cookie is only visible to example.gitlab.io
document.cookie = "key=value";

// Unsafe: This cookie is visible to example.gitlab.io and its subdomains,
// regardless of the presence of the leading dot.
document.cookie = "key=value;domain=.example.gitlab.io";
document.cookie = "key=value;domain=example.gitlab.io";
```

This issue doesn't affect users with a custom domain, or users who don't set any
cookies manually with JavaScript.

### Shared cookies

By default, every project in a group shares the same domain, for example, group.gitlab.io. This means that cookies are also shared for all projects in a group.

To ensure each project uses different cookies, turn on the Pages unique domains feature for your project.

## Unique domains

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/163523) unique domain URLs to be shorter in GitLab 17.4.

By default, every new project uses Pages unique domains to prevent projects in the same group
from sharing cookies.

The project maintainer can turn off this feature:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Clear the checkbox.
1. Select.

For example URLs, see [GitLab Pages default domain names](https://docs.gitlab.com/user/project/getting_started_part_one.md#gitlab-pages-default-domain-names).

## Primary domain

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/481334) in GitLab 17.8.

When you use GitLab Pages with custom domains, you can redirect all requests to GitLab Pages to a primary domain.
When the primary domain is selected, users receive 308 Permanent Redirect status that redirects the browser to the
selected primary domain. Browsers might cache this redirect.

Prerequisites:

- You must have the Maintainer or Owner role for the project.
- A [custom domain](https://docs.gitlab.com/user/project/custom_domains_ssl_tls_certification/_index.md#set-up-a-custom-domain) must be set up.

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. From the dropdown list, select the domain to redirect to.
1. Select.

## Expiring deployments

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/162826) in GitLab 17.4.
- Support for variables [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/492289) in GitLab 17.11.

You can configure your Pages deployments to be automatically deleted after
a period of time has passed by specifying a duration at [pages.expire_in](by-subject/gitlab/ci/gitlab-ci-yaml.md):

```yaml
create-pages:
  stage: deploy
  script:
    - ...
  pages:  # specifies that this is a Pages job and publishes the default public directory
    expire_in: 1 week
```

Expired deployments are stopped by a cron job that runs every 10 minutes.
Stopped deployments are subsequently deleted by another cron job that also
runs every 10 minutes. To recover it, follow the steps described in
Recover a stopped deployment.

A stopped or deleted deployment is no longer available on the web. You
see a 404 Not found error page at its URL, until another deployment is created
with the same URL configuration.

The previous YAML example uses user-defined job names.

## Recover a stopped deployment

Prerequisites:

- You must have the Maintainer or Owner role for the project.

To recover a stopped deployment that has not yet been deleted:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Near turn on the toggle.
   If your deployment has not been deleted yet, it should be included in the
   list.
1. Expand the deployment you want to recover and select.
