---
title: "Use the GitLab Duo CLI: Related topics"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/use
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Use the GitLab Duo CLI: Related topics."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use-6.md
---

# Use the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/use · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the GitLab Duo CLI: Related topics.

## Related topics

- [GitLab Duo CLI complete reference](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/blob/main/packages/cli/app/docs/cli-reference.md)
- [Security considerations for editor extensions](https://docs.gitlab.com/editor_extensions/security_considerations.md)
- [GitLab CLI](https://docs.gitlab.com/cli/)
- [Customize GitLab Duo Agent Platform](by-subject/gitlab/user/gitlab-user-duo-agent-platform-customize.md)
- [GitLab Duo Agent Platform sessions](by-subject/gitlab/user/gitlab-user-duo-agent-platform-sessions.md)

## Troubleshooting

When working with the GitLab Duo CLI, you might encounter the following issues.

## Certificate errors

You might encounter certificate errors:

```plaintext
Error: unable to verify the first certificate
Error: self-signed certificate in certificate chain
```

These errors occur if your organization uses a custom Certificate Authority (CA)
for an HTTPS-intercepting proxy or similar.

To resolve certificate errors, use one of the following methods:

- Use the system certificate store (recommended):
  1. If your CA certificate is installed in your operating system's certificate store, configure
     Node.js to use it. Requires Node.js 22.15.0, 23.9.0, or 24.0.0 and later.
  1. If you run the GitLab Duo CLI in a container, install the CA certificate in the container's
     system store, not the host system store.

     ```shell
     export NODE_OPTIONS="--use-system-ca"
     ```

- Specify a CA certificate file:
  1. For older Node.js versions, or when the CA certificate is not in the system store, point Node.js
     to the certificate file directly. The file must be in PEM format.
  1. If you run the GitLab Duo CLI in a container, set the path to a location in the container.
     Use a volume mount to provide the certificate file.

     ```shell
     export NODE_EXTRA_CA_CERTS=/path/to/custom-ca.pem
     ```

## Ignore certificate errors

If you still encounter certificate errors, you can disable certificate verification.

> [!warning]
> Disabling certificate verification is a security risk.
> You should not disable verification in production environments.

Certificate errors alert you to potential security breaches, so you should disable
certificate verification only when you are confident that disabling verification is safe.

Prerequisites:

- You verified the certificate chain in your browser, or your administrator
  confirmed that this error is safe to ignore.

To disable certificate verification:

```shell
export NODE_TLS_REJECT_UNAUTHORIZED=0
```
