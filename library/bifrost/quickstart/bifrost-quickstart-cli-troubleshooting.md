---
title: "Troubleshooting"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/cli/troubleshooting.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Troubleshooting."
relates_to:
---

# Troubleshooting

> Source: https://docs.getbifrost.ai/quickstart/cli/troubleshooting.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Troubleshooting.

> Resolve common Bifrost CLI errors with authentication, management permissions, contexts, models, and coding agents.

Start with bifrost doctor and bifrost auth status --output json. They show whether the gateway is reachable, which credentials the current context holds, and whether model discovery works. Exit code 3 means an authentication or authorization failure; see [exit codes](by-subject/bifrost/quickstart/bifrost-quickstart-cli-commands.md).

> [accordion] Exit code 3 or 401 after SSO login
>
> Run bifrost auth status --output json. For inference, inference_credential_type must be enterprise-sso or virtual-key. Administrative commands need a management API key; SSO alone returns an authorization error. If the session expired, run bifrost auth login.

> [accordion] 403 on a management command
>
> The management API key lacks the required scope. Run bifrost auth whoami to list its permissions, and ask an administrator to update the key's scopes under Settings → API Keys.

> [accordion] no gateway URL configured
>
> Add a context with bifrost context add <name> --base-url <url> --use, or pass --base-url with credential environment variables.

> [accordion] persistent authentication requires a named context
>
> auth login, auth set-virtual-key, and auth set-management-key store secrets only in a named context. Add one first.

> [accordion] insecure gateway URL: HTTPS is required
>
> Use an https:// URL for any host other than localhost, 127.0.0.1, or ::1.

> [accordion] Models do not load or a model is rejected
>
> Run bifrost doctor and bifrost models list --output json. Confirm a provider is configured and the virtual key or access profile allows the model. Under the default version: 2 semantics, an empty provider-key model allow-list or virtual-key allowed_models list denies all models in that scope; use ["*"] to allow all.

## Troubleshooting (continued 1)

> [accordion] Gemini asks for an API key
>
> Store a virtual key with bifrost auth set-virtual-key --stdin. Gemini CLI cannot use an SSO session.

> [accordion] Claude Code uses a virtual key instead of SSO
>
> A previous bifrost configure claude left ANTHROPIC_AUTH_TOKEN in ~/.claude/settings.json. Run bifrost unconfigure claude.

> [accordion] configure or unconfigure refuses to change a file
>
> The file changed after Bifrost configured it, or a previous attempt did not finish. Review the file, then rerun with --force.

## Next steps

> [card] [Enterprise setup](by-subject/bifrost/quickstart/bifrost-quickstart-cli-enterprise-setup.md)
>
> Sign in with SSO and add a management API key.

> [card] [Coding agents](by-subject/bifrost/quickstart/bifrost-quickstart-cli-coding-agents.md)
>
> Launch Claude Code, Codex, OpenCode, or Gemini through Bifrost.
