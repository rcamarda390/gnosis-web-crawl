---
title: "Set up Claude Code with Amazon Bedrock: 3. Setup harness (cont. 2)"
category: runbooks
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/runbooks/claude-code-bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Set up Claude Code with Amazon Bedrock: 3. Setup harness (cont. 2)."
relates_to: ["bifrost-runbooks-claude-code-bedrock", "bifrost-runbooks-claude-code-bedrock-2"]
---

# Set up Claude Code with Amazon Bedrock

> Source: https://docs.getbifrost.ai/runbooks/claude-code-bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Set up Claude Code with Amazon Bedrock: 3. Setup harness (cont. 2).

## 3. Setup harness (cont. 2)

    * Results are cached in `~/.claude/cache/gateway-models.json`.
    * A managed `availableModels` policy can filter the discovered list further.
    * Bifrost's Anthropic-compatible model response removes the `bedrock/` prefix. Selecting a discovered entry therefore sends a bare deployment name, which must resolve to Bedrock through the virtual key or a routing rule.

    See Claude Code's [gateway protocol reference](https://code.claude.com/docs/en/llm-gateway-protocol) and [model configuration guide](https://code.claude.com/docs/en/model-config) for the current discovery behavior and tier variables.
  </Tab>
</Tabs>

## 4. Test Claude Code

Start Claude Code normally and run:

```text theme={null}
/model
```

* **Discovery disabled:** Select the built-in Claude tier that maps to the deployment you configured through `ANTHROPIC_MODEL` or the corresponding default tier variable.
* **Discovery enabled:** Select either the configured `claude-*` deployment under **From gateway** or the matching built-in Claude tier.
* **With Edge:** Select the desired model as you normally would.

After selecting the model, send:

```text theme={null}
Reply with claude-code-bedrock-ok. Do not call any tools.
```

Open **Logs** in Bifrost and confirm the request used `bedrock` and resolved the expected deployment to its Bedrock model ID.

## Troubleshooting

| Symptom | Cause | Fix |
| - | - | - |
| Deployment is absent from `/anthropic/v1/models` | It is missing from the provider-key or virtual-key allowlist | Add the bare deployment name to both allowlists, or intentionally use `*` on the provider key |
| Bifrost lists the deployment but Claude Code does not | Its name does not begin with `claude` or `anthropic`, discovery was skipped, or managed settings filtered it | Rename the deployment, check the discovery variables, and inspect the discovery cache |
| `could not auto resolve a provider` after selecting a discovered model | Claude Code sent a bare deployment name that did not resolve unambiguously | Use a Bedrock-only virtual key or add a Bedrock routing rule |
| The wrong model is used | A top-level Claude Code `model` setting overrides the environment variables | Remove the setting, restart Claude Code, and check `/model` |
| Request headers are rejected | Bifrost Client Settings do not allow all required Claude Code headers | Set Allowed Headers to `*` or add the missing headers |

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
