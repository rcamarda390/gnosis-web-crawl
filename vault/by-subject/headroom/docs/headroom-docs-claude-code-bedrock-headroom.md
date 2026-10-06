---
title: "Claude Code + AWS Bedrock, with Headroom compression"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/claude-code-bedrock-headroom.md
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Claude Code + AWS Bedrock, with Headroom compression."
relates_to: ["headroom-docs-claude-code-bedrock-headroom-2"]
---

# Claude Code + AWS Bedrock, with Headroom compression

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/claude-code-bedrock-headroom.md · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Claude Code + AWS Bedrock, with Headroom compression.

*Validated end-to-end on 2026-06-26 (Claude Code 2.1, Headroom 0.27.0, ap-southeast-2).*

This is the **working, tested** way to run **Claude Code** against **Claude models on
AWS Bedrock** with **Headroom compressing the context** in the middle.

## TL;DR

Run Claude Code in **normal Anthropic mode** (NOT Bedrock mode) pointed at a local
Headroom proxy, and let **Headroom** be the thing that talks to Bedrock:

```
Claude Code  ──ANTHROPIC_BASE_URL──▶  Headroom proxy  ──LiteLLM (bedrock)──▶  AWS Bedrock
 (normal mode)     (plain http)        (compresses)         (your AWS creds)      (Claude)
```

One non-obvious requirement makes the difference between "works" and "silently bypasses
the proxy":

1. **`CLAUDE_CODE_USE_BEDROCK=0`** — Without this, Claude Code sees the
   `CLAUDE_CODE_USE_BEDROCK=1` flag and calls Bedrock directly via the AWS SDK,
   completely bypassing `ANTHROPIC_BASE_URL` and the proxy.

## Why not "just set CLAUDE_CODE_USE_BEDROCK=1"?

That approach **does not work** with Headroom. When `CLAUDE_CODE_USE_BEDROCK=1` is set,
Claude Code calls Bedrock directly using the AWS SDK — `ANTHROPIC_BASE_URL` is ignored
entirely and the proxy never receives a byte. Use the Anthropic-mode path below.

## Prerequisites

- **AWS credentials** configured for your environment (env vars, `~/.aws/credentials`,
  instance profile, or SSO via `aws sso login`). Confirm direct access works before
  involving Headroom:
  ```bash
  aws bedrock-runtime invoke-model \
    --region us-east-1 \
    --model-id anthropic.claude-3-haiku-20240307-v1:0 \
    --body '{"anthropic_version":"bedrock-2023-05-31","max_tokens":20,"messages":[{"role":"user","content":"hi"}]}' \
    /tmp/out.json
  ```
- **boto3** in the proxy's Python environment (for dynamic inference profile discovery):
  ```bash
  pip install boto3
  ```
- **IAM permissions** for the models you intend to use — at minimum
  `bedrock:InvokeModel` and `bedrock:InvokeModelWithResponseStream`. For application
  inference profiles, scope to the specific profile ARN:
  ```json
  {
    "Effect": "Allow",
    "Action": ["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"],
    "Resource": ["arn:aws:bedrock:<region>:<account>:application-inference-profile/<id>"]
  }
  ```

## Terminal 1 — start the Headroom proxy (Bedrock backend)

```bash
headroom proxy --port 8787 \
  --backend bedrock \
  --region us-east-1
```

With a named AWS SSO profile:

```bash
headroom proxy --port 8787 \
  --backend bedrock \
  --region us-east-1 \
  --bedrock-profile my-sso-profile
```

On startup the proxy calls `list_inference_profiles` to build a model map. Confirm it
is routing correctly by checking the LiteLLM log lines — you should see:

```
LiteLLM completion() model= converse/arn:aws:... provider = bedrock
```
