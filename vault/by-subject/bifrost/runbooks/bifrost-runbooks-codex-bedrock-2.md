---
title: "Set up Codex CLI with Amazon Bedrock: 3. Setup harness"
category: runbooks
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/runbooks/codex-bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Set up Codex CLI with Amazon Bedrock: 3. Setup harness."
relates_to: ["bifrost-runbooks-codex-bedrock", "bifrost-runbooks-codex-bedrock-3"]
---

# Set up Codex CLI with Amazon Bedrock

> Source: https://docs.getbifrost.ai/runbooks/codex-bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Set up Codex CLI with Amazon Bedrock: 3. Setup harness.

## 3. Setup harness

<Tabs>
  <Tab title="With Edge installed">
    Bifrost Edge provides the more seamless setup: it routes Codex CLI traffic through Bifrost at the machine level, so you do not need to configure a custom provider, gateway URL, or virtual key in Codex.

    1. Install or deploy Bifrost Edge by following [Deploy with MDM](/edge/deployment-mdm). If Edge is already installed, skip this step.
    2. Complete the one-time setup approval and sign in through your browser.
    3. Open Edge from the menu bar or system tray, select the virtual key configured in the previous step, and confirm that Edge is connected.
    4. Confirm that Codex CLI is allowed by your organization's [AI app policy](/edge/app-governance).
    5. Install Codex using the [official Codex CLI guide](https://developers.openai.com/codex/cli/), then start it normally. No changes to `~/.codex/config.toml` or `BIFROST_API_KEY` are required.

    Edge now routes Codex CLI requests through Bifrost in the background. For more detail about the user experience, see [How Edge works](/edge/how-it-works).
  </Tab>

  <Tab title="Without Edge installed">
    Install Codex using the [official Codex CLI guide](https://developers.openai.com/codex/cli/).

    Put the provider configuration in the user-level `~/.codex/config.toml`:

    ```toml theme={null}
    model = "bedrock/gpt-5.5"
    model_provider = "bifrost_bedrock"

    [model_providers.bifrost_bedrock]
    name = "Bifrost - Amazon Bedrock"
    base_url = "https://gateway.example.com/openai/v1"
    env_key = "BIFROST_API_KEY"
    wire_api = "responses"
    supports_websockets = false
    ```

    Replace only the gateway host; keep `/openai/v1` in the URL.

## 3. Setup harness (cont. 1)

    <Warning>
      Provider and authentication settings must be in the user-level configuration. Codex ignores `model_provider` and `model_providers` in project-local `.codex/config.toml` files. See the [Codex configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference#configtoml).
    </Warning>

    Export the virtual key in the shell that starts Codex:

    ```bash theme={null}
    export BIFROST_API_KEY="your-bifrost-virtual-key"
    ```

    Setting `supports_websockets = false` keeps Codex on HTTPS Responses requests for this custom provider.

    The `bifrost_bedrock` provider ID is intentionally custom. `openai`, `ollama`, and `lmstudio` are reserved Codex provider IDs. See [Custom model providers](https://learn.chatgpt.com/docs/config-file/config-advanced#custom-model-providers).
  </Tab>
</Tabs>

## 4. Test Codex

With Edge, start Codex normally:

```bash theme={null}
codex
```

Without Edge, start Codex with the configured default, or select the model explicitly:

```bash theme={null}
codex --model bedrock/gpt-5.5
```

Inside Codex, run `/status`. Without Edge, confirm the provider is `bifrost_bedrock` and the model is `bedrock/gpt-5.5`. With Edge, no custom Bifrost provider appears in Codex; confirm that Edge is connected instead. Then send:

```text theme={null}
Reply with codex-bedrock-ok. Do not call any tools.
```

Open **Logs** in Bifrost and confirm the request used `bedrock` and resolved the expected deployment to its Bedrock model ID.
