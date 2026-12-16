---
title: "Security"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/security.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Security."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-security-2.md
---

# Security

> Source: https://www.agent-memory.dev/docs/security.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Security.

> Authentication, request rules, confined file paths, scrubbing, and supply chain verification
The REST API requires authentication by default, confines every file-touching endpoint to known roots, and redacts secrets before anything is stored. This page covers those request-level protections. The AGENTMEMORY\_SECRET flag itself is documented in [configuration](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).

## Authentication

When AGENTMEMORY\_SECRET is not set (in the shell or in ~/.agentmemory/.env), the server generates a random secret into ~/.agentmemory/secret with mode 0600 on first start, readable only by the user running the daemon.
These bundled clients discover that file for loopback URLs:
| Reads the generated secret |
| - |
| The CLI and the viewer |
| The hooks under plugin/scripts |
| The MCP server and the @agentmemory/mcp shim |
| Configs written by agentmemory connect |
| The bundled OpenCode, Pi, OMP, DSH, OpenClaw and filesystem-watcher integrations |
Hermes's native provider uses Hermes-managed scoped credentials instead; configure the daemon credential with hermes memory setup, including for localhost.
The public /agentmemory/livez probe needs no token and checks only that the service responds. /agentmemory/health, /agentmemory/status, and other protected requests need the header:
```bash theme={"dark"}
# Default generated secret; use your configured value if you set one.
read -r AGENTMEMORY\_SECRET < "$HOME/.agentmemory/secret"
curl -H "Authorization: Bearer $AGENTMEMORY\_SECRET" http://localhost:3111/agentmemory/status
```
An explicit AGENTMEMORY\_SECRET always wins over the generated file. Mesh sync endpoints require one set explicitly on both peers; the generated secret is never enough for mesh.
Clients resolve the secret in this order:
| Order | Source |
| - | - |
| 1 | AGENTMEMORY\_SECRET in the environment |
| 2 | AGENTMEMORY\_SECRET in ~/.agentmemory/.env |
| 3 | The generated ~/.agentmemory/secret file |
> [!NOTE]
>
> The stored secret is only ever sent to loopback URLs (localhost, 127.0.0.0/8, ::1). Pointing a client at a remote AGENTMEMORY\_URL means setting AGENTMEMORY\_SECRET explicitly; see [deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).

## Turning auth off and binding to other addresses

There is no setting that turns authentication off. When AGENTMEMORY\_SECRET is not set, the worker generates a secret. To make hand-written calls simpler, set AGENTMEMORY\_SECRET to a value you choose and send it from your scripts.
The native CLI binds the REST API and the engine to 127.0.0.1. It writes the Compose project file again on each start, so an edit to the bind address in that file does not last. The viewer binds to 127.0.0.1 unless you set AGENTMEMORY\_VIEWER\_HOST. A non-loopback viewer address needs VIEWER\_ALLOWED\_HOSTS, a comma-separated list of trusted Host header values; without it the viewer refuses to start. On such an address, every viewer proxy request needs the bearer token.
To reach agentmemory from another machine:
\* Use the [Docker deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md). Inside the container, REST and the viewer listen on 0.0.0.0. The Compose file and the docker run examples publish them on 127.0.0.1 of the host. Change the published address only behind TLS.
\* Or keep the loopback bind and put a reverse proxy with TLS in front of port 3111.
> [!WARNING]
>
> Anyone who can reach the REST port with the secret can read and delete all memories. Set an explicit, long AGENTMEMORY\_SECRET, serve the API over HTTPS, and limit network access to the port. Clients refuse to send AGENTMEMORY\_SECRET over plain http:// to a non-loopback host. See [Deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).
