---
title: "AWS Bedrock: 1. Explicit Credentials"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock: 1. Explicit Credentials."
relates_to: ["bifrost-providers-supported-providers-bedrock", "bifrost-providers-supported-providers-bedrock-3"]
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock: 1. Explicit Credentials.

## 1. Explicit Credentials

Provide `access_key` and `secret_key` directly. Optionally include `session_token` for temporary credentials.

<Tabs>
  <Tab title="Web UI">
    <Frame>
      <img src="https://mintcdn.com/bifrost/yMrf9PoN6zx_eXsX/media/ui-bedrock-explicit-credentials-auth-setup.png?fit=max&auto=format&n=yMrf9PoN6zx_eXsX&q=85&s=15b15a85e4b4ad7047aeda44494b66ce" alt="AWS Bedrock explicit credentials authentication setup in the Bifrost Web UI showing Access Key, Secret Key, Session Token, and Region fields" width="3492" height="2366" data-path="media/ui-bedrock-explicit-credentials-auth-setup.png" />
    </Frame>

    1. Navigate to **"Model Providers"** → **"Configurations"** → **"AWS Bedrock"**
    2. Click **"Add Key"** (or edit an existing key)
    3. Under **Authentication Method**, select **"Explicit Credentials"**
    4. Set **Access Key**: Your AWS access key ID
    5. Set **Secret Key**: Your AWS secret access key
    6. Set **Session Token** (Optional): For temporary/assumed credentials
    7. Set **Region**: e.g., `us-east-1`
    8. Configure **Aliases**: Map model names to inference profile IDs - see [Inference Profiles & ARN Configuration](#inference-profiles--arn-configuration) when using inference profiles
    9. Save
  </Tab>

## 1. Explicit Credentials (cont. 1)

  <Tab title="API">
    ```bash theme={null}
    # Step 1: Create the provider
    curl -X POST http://localhost:8080/api/providers \
      -H "Content-Type: application/json" \
      -d '{"provider": "bedrock"}'

    # Step 2: Create a key (Explicit Credentials)
    curl -X POST http://localhost:8080/api/providers/bedrock/keys \
      -H "Content-Type: application/json" \
      -d '{
        "name": "bedrock-key",
        "models": ["*"],
        "weight": 1.0,
        "aliases": {
          "claude-3-5-sonnet": "us.anthropic.claude-3-5-sonnet-20241022-v2:0"
        },
        "bedrock_key_config": {
          "access_key": "env.AWS_ACCESS_KEY_ID",
          "secret_key": "env.AWS_SECRET_ACCESS_KEY",
          "session_token": "env.AWS_SESSION_TOKEN",
          "region": "us-east-1"
        }
      }'
    ```

    <Note>
      **On v1.4.x**, two differences apply:

      * Pass `keys` directly in the `POST /api/providers` body - there is no separate `/api/providers/{provider}/keys` endpoint.
      * Replace the top-level `aliases` with `"deployments"` inside `bedrock_key_config`:

      ```json theme={null}
      "bedrock_key_config": {
        "access_key": "env.AWS_ACCESS_KEY_ID",
        "secret_key": "env.AWS_SECRET_ACCESS_KEY",
        "region": "us-east-1",
        "deployments": {
          "claude-3-5-sonnet": "arn:aws:bedrock:us-east-1::foundation-model/..."
        }
      }
      ```
    </Note>
  </Tab>
