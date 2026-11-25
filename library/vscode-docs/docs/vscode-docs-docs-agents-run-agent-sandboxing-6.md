---
title: "Sandbox Copilot agent sessions: Mask environment variables"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Sandbox Copilot agent sessions: Mask environment variables."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing-7.md
---

# Sandbox Copilot agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sandbox Copilot agent sessions: Mask environment variables.

## Mask environment variables

Use setting(chat.agent.sandbox.credentials.envVars) to protect environment variable values from sandboxed tools. Tools receive placeholders, and the sandbox supplies the real values only in HTTPS requests to the hosts listed in injectHosts.

Enter variable names, not secret values. For example, mask API_TOKEN and supply its value only to api.example.com:

```json
{
    "chat.agent.sandbox.credentials.envVars": {
        "API_TOKEN": {
            "injectHosts": ["api.example.com"]
        }
    }
}
```

On Windows, masking requires local-network access. On Windows and macOS, tools that rely on the operating system's certificate store might also need sandbox CA certificate trust.

For the configuration reference, see [AI sandbox and network settings](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md).

## Troubleshoot agent sandboxing

Run /sandbox policy first to identify the execution machine and effective restrictions. Then follow the guidance for the problem you see:

| Symptom | Next step |
|---|---|
| The sandbox can't start or reports missing dependencies. | Check platform requirements and install dependencies where the agent runs. |
| A command can't read or write a path. | Check file permissions before considering unsandboxed execution. |
| A network request is blocked. | Review the allowed destinations and outbound-access setting in network configuration. |
| A Windows command can't reach the sandbox proxy. | Check local-network access. |
| Tools report HTTPS, certificate-verification, or authentication errors. | Check sandbox CA certificate trust. A certificate error doesn't necessarily mean an account or token is invalid. |
| The sandbox toggle is locked or a restriction can't be relaxed. | Check organization-managed sandboxing. |
