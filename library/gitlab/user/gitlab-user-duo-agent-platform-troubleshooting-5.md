---
title: "Troubleshooting the GitLab Duo Agent Platform: Error: SSL certificate OpenSSL verify result: unable to get local issuer "
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Troubleshooting the GitLab Duo Agent Platform: Error: SSL certificate OpenSSL verify result: unable to get local issuer ."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-troubleshooting.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-troubleshooting-4.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-troubleshooting-6.md
---

# Troubleshooting the GitLab Duo Agent Platform

> Source: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting the GitLab Duo Agent Platform: Error: SSL certificate OpenSSL verify result: unable to get local issuer .

## Error: SSL certificate OpenSSL verify result: unable to get local issuer certificate (20)

On GitLab Self-Managed instances that use custom or self-signed CA certificates, this message might display
when a git command in a CI/CD job script runs without your CA, because the job image does not trust the CA
and GIT_SSL_CAINFO is not set.

If the runner trusts your CA through its tls-ca-file setting or its host certificate store,
get_sources succeeds.
In a flow, the job script hides this message,
and GitLab Duo CLI reports UNABLE_TO_VERIFY_LEAF_SIGNATURE instead.

To resolve this issue when the
[sandbox is not applied](https://docs.gitlab.com/user/duo_agent_platform/environment_sandbox.md#when-the-sandbox-is-applied),
set the GIT_SSL_CAINFO environment variable at the runner level
in the [config.toml](https://docs.gitlab.com/runner/configuration/advanced-configuration/) file.
Then mount the CA certificate into the container:

```toml
[[runners]]
  environment = ["GIT_SSL_CAINFO=/etc/gitlab-runner/certs/ca.crt"]
  [runners.docker]
    volumes = ["/path/to/your/ca-bundle.crt:/etc/gitlab-runner/certs/ca.crt:ro"]
```

Replace /path/to/your/ca-bundle.crt with the path to your CA certificate bundle on the runner host.
The file must be a PEM-formatted CA bundle that contains your root CA and any intermediate certificates.

You might expect to set this as a CI/CD variable, but custom CI/CD variables are
[not available](https://docs.gitlab.com/user/duo_agent_platform/flows/execution/execution-variables.md#custom-cicd-variables) in GitLab Duo Agent Platform jobs.
You must use the runner's config.toml environment directive instead.

To connect GitLab Duo CLI to your GitLab instance over a custom CA, add NODE_EXTRA_CA_CERTS
to the same environment line:

```toml
[[runners]]
  environment = [
    "GIT_SSL_CAINFO=/etc/gitlab-runner/certs/ca.crt",
    "NODE_EXTRA_CA_CERTS=/etc/gitlab-runner/certs/ca.crt"
  ]
  [runners.docker]
    volumes = ["/path/to/your/ca-bundle.crt:/etc/gitlab-runner/certs/ca.crt:ro"]
```

## Error: SSL certificate OpenSSL verify result: unable to get local issuer certificate (20) (cont. 1)

The GitLab Duo CLI runs inside the Anthropic Sandbox Runtime (SRT), which starts with an
empty environment. When the following certificate, proxy, and locale variables are set in the job,
they are forwarded into the sandbox:

- NODE_EXTRA_CA_CERTS
- HTTP_PROXY, HTTPS_PROXY, and NO_PROXY
- The lowercase equivalents http_proxy, https_proxy, and no_proxy
- LANG and LC_ALL, so the sandbox keeps the locale of the image

Set these variables in the runner's environment directive, or export them in the
setup_script of your agent-config.yml file. Other variables are not forwarded.

In GitLab 19.4 and earlier, the sandbox does not forward these variables, so neither route reaches it.
In GitLab 19.5 and later, the sandbox forwards them.

These variables apply to all Node.js network traffic in the sandbox, not only to
connections to your GitLab instance. NODE_EXTRA_CA_CERTS points to a file, so mount the
CA certificate into the container as shown earlier.

NODE_TLS_REJECT_UNAUTHORIZED is not forwarded, because setting it to 0 turns off TLS
verification. Use NODE_EXTRA_CA_CERTS instead.

When the sandbox is not applied, the runner's environment also reaches the tools the flow runs:

- git reads GIT_SSL_CAINFO.
- glab reads SSL_CERT_FILE or CA_CERT.
- curl reads SSL_CERT_FILE or CURL_CA_BUNDLE.

When the sandbox is applied, the job log shows SRT sandbox test successful.
GIT_SSL_CAINFO and SSL_CERT_FILE are not forwarded into it, so git, glab, and curl
fail with certificate errors even when GitLab Duo CLI connects.

To fix these errors, add your CA to the image's system trust store:
