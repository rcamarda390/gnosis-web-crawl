---
title: "Other MCP clients: Manual installs"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/other-mcp-clients.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Other MCP clients: Manual installs."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients-3.md
---

# Other MCP clients

> Source: https://www.agent-memory.dev/docs/integrations/other-mcp-clients.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Other MCP clients: Manual installs.

## Manual installs

> [tab] Claude Desktop
>
> No connect adapter; merge the standard block into claude_desktop_config.json (Application Support) yourself:
>
> ```json claude_desktop_config.json theme={"dark"}
> {
>   "mcpServers": {
>     "agentmemory": {
>       "command": "npx",
>       "args": ["-y", "@agentmemory/mcp"],
>       "env": {
>         "AGENTMEMORY_URL": "http://localhost:3111"
>       }
>     }
>   }
> }
> ```
>
> Merge the agentmemory key into the existing mcpServers object rather than replacing the file, then restart Claude Desktop.

> [tab] Roo Code / Kilo Code
>
> Both are Cline forks with the same Settings UI: MCP Servers, Edit, paste the same mcpServers block shown on the [Cline](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cline.md) page. Neither has its own connect adapter; there is no file path to automate against.

> [tab] Goose
>
> Same mcpServers block as Claude Desktop, added through goose configure → Add Extension → MCP. A direct YAML edit at ~/.config/goose/config.yaml also works, but Goose's schema uses extensions: and cmd, not mcpServers: and command.

> [tab] Aider
>
> Aider has no MCP support and no connect adapter. Use the [authenticated REST example](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md) with your configured credential.

> [tab] OpenHuman
>
> ```bash theme={"dark"}
> npx @agentmemory/agentmemory connect openhuman
> ```
>
> connect openhuman detects ~/.openhuman/ and reports a stub: no integrations/openhuman/ folder exists in the repo yet. OpenHuman is a Memory-trait host; the expected wiring is its Memory trait implemented against the REST proxy at http://localhost:3111. Automation lands once that integration folder does.

## Any other MCP client

The standalone stdio server works with any MCP host:

```bash theme={"dark"}
npx @agentmemory/mcp
```

Point the host's config at that command with AGENTMEMORY_URL in the env. For a loopback URL, the shim resolves the generated secret at ~/.agentmemory/secret itself (the same order the CLI uses: environment, then ~/.agentmemory/.env, then that file), so a local setup needs no AGENTMEMORY_SECRET value. Point the host at a non-loopback AGENTMEMORY_URL and you must set AGENTMEMORY_SECRET explicitly in the env block and use https:// (or a loopback tunnel), since the generated secret is never sent off loopback and the shim refuses to send a secret over plain http:// to a remote host (tool calls return the error instead of falling back to the local store); see [security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md).

The shim lists the tools enabled on the daemon. If the daemon is unreachable, it can fall back to seven tools backed by ~/.agentmemory/standalone.json (override with STANDALONE_PERSIST_PATH). The daemon does not read this file. Set AGENTMEMORY_FORCE_PROXY=1 in the MCP host's environment to require the daemon instead.
