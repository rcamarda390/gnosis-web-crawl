---
title: "Hermes Agent"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/hermes.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Hermes Agent."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-hermes-2.md
---

# Hermes Agent

> Source: https://www.agent-memory.dev/docs/integrations/hermes.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Hermes Agent.

> A native memory provider with profile scope, bundled skills, and optional MCP

The connector installs the native provider and bundled skills from @agentmemory/agentmemory. Native recall and capture follow the active Hermes profile and, on a messaging gateway, the author of each turn.

## Install from the Hermes plugin catalog

agentmemory is listed in the [Hermes plugin catalog](https://hermes-agent.nousresearch.com/marketplace/agentmemory). Start AgentMemory in a separate terminal, then install the reviewed entry and select it as the memory provider:

```bash theme={"dark"}
hermes plugins install agentmemory
hermes memory setup
hermes memory status
```

Hermes Desktop installs the same entry from hermes://plugin/install?catalog=agentmemory. The catalog pins the commit that Hermes reviewed, so it can lag the latest npm release. To get the current release and the bundled skills, use the connector below.

## Setup with the connector

Start AgentMemory in a separate terminal, then run these commands with the same HERMES_HOME used to launch Hermes:

```bash theme={"dark"}
agentmemory connect hermes
hermes memory setup
hermes memory status
```

In the setup wizard, select AgentMemory and enter the backend URL and bearer credential. An optional project name overrides workspace detection. The default home is ~/.hermes.

The connector installs the provider in $HERMES_HOME/plugins/agentmemory, installs skills in $HERMES_HOME/skills/agentmemory, and enables the provider in config.yaml, preserving unrelated YAML settings. A different memory provider, disabled integration, or customized managed files requires an explicit --force, with a backup. --dry-run previews setup. Reconnect after upgrading AgentMemory.

Setup does not start the backend or verify authentication. hermes memory status checks configuration and provider loading. Save a distinctive fact with memory_save, then recall it with memory_recall in a new session under the same home and project. Repeat after restarting AgentMemory with the same data directory. A different Hermes home should not automatically recall the first profile's fact.

## Credentials and scope

The native provider reads credentials through Hermes's scoped secret API. It does not read AgentMemory's .env or secret files or legacy credentials in agentmemory.json. Supply the daemon's credential through hermes memory setup, including for localhost.

URL precedence is the active Hermes scope's AGENTMEMORY_URL, the active home's non-secret agentmemory.json, then http://localhost:3111. Same-endpoint credential rotations apply on the next request; endpoint or identity changes require a fresh session. Missing or mismatched credential scopes fail closed.

Native tools default to the active project and an identity derived from the Hermes home and turn author. AGENTMEMORY_PROJECT_NAME and AGENTMEMORY_AGENT_ID allow deliberate overrides. Moving a profile directory changes its default identity. These are application-level filters, not separate backend authorization. Legacy unscoped records are not included automatically.

Use HTTPS for remote endpoints. AGENTMEMORY_REQUIRE_HTTPS=1 rejects bearer authentication over remote plaintext HTTP; otherwise it warns. Redirects are refused, and failed requests do not report an empty successful recall or save into a fallback store.

## Lifecycle and limits

The provider supplies scoped recall before model calls, captures conversation turns, finalizes switched or ended sessions, provides context before compaction, and mirrors native memory writes. It also exposes memory_recall, memory_save, and memory_search directly.

Capture retains up to 500 user characters and 2,000 assistant characters per turn. It does not capture individual tool executions. Automatic recall excludes project-wide lessons because they do not carry the provider's author scope. Shutdown waits are bounded, there is no durable offline queue, and notifications without stable event IDs are not deduplicated by the provider.

A native replacement evolves an earlier record only when its exact identity is known. Removing a Hermes entry does not delete AgentMemory records; use explicit deletion with verified record IDs.
