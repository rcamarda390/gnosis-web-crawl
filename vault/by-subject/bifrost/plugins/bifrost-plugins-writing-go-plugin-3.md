---
title: "Writing Go Plugins: Step 2: Implement the Plugin Interface (cont. 2)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing Go Plugins: Step 2: Implement the Plugin Interface (cont. 2)."
relates_to: ["bifrost-plugins-writing-go-plugin", "bifrost-plugins-writing-go-plugin-2", "bifrost-plugins-writing-go-plugin-4"]
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing Go Plugins: Step 2: Implement the Plugin Interface (cont. 2).

## Step 2: Implement the Plugin Interface (cont. 2)

    <Note>
      This skeleton only shows the LLM and HTTP transport hooks. Plugins that need to intercept the **MCP gateway** (per-tool-call governance, transport-setup mutation) can also export `PreMCPHook` / `PostMCPHook` / `PreMCPConnectionHook` / `PostMCPConnectionHook` — see [MCP plugin hooks overview](#mcp-plugin-hooks-overview-sup-v1-5-x-sup) below.
    </Note>
  </Tab>
