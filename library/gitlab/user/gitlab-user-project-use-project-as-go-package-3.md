---
title: "Use a project as a Go package: Use HTTP to access the Geo secondary"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/use_project_as_go_package
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Use a project as a Go package: Use HTTP to access the Geo secondary."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-use-project-as-go-package.md
  - by-subject/gitlab/user/gitlab-user-project-use-project-as-go-package-2.md
---

# Use a project as a Go package

> Source: https://docs.gitlab.com/user/project/use_project_as_go_package · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Use a project as a Go package: Use HTTP to access the Geo secondary.

## Use HTTP to access the Geo secondary

You must use persistent access tokens that replicate to the secondary server. You cannot use
CI/CD job tokens to fetch Go modules with HTTP.

To access the Geo secondary server with HTTP:

1. Add a Git insteadOf redirect on the client:

   ```shell
   git config --global url."https://gitlab-secondary.example.com".insteadOf "https://gitlab.example.com"
   ```

   - For gitlab.example.com, use the primary site domain name.
   - For gitlab-secondary.example.com, use the secondary site domain name.

1. Generate a [personal access token](https://docs.gitlab.com/user/profile/personal_access_tokens.md) and
   add the credentials in the client's ~/.netrc file:

   ```shell
   machine gitlab.example.com login USERNAME password TOKEN
   machine gitlab-secondary.example.com login USERNAME password TOKEN
   ```

The go get request generates HTTP traffic to the primary Geo server. When the module
download starts, the insteadOf configuration sends the traffic to the secondary Geo server.
