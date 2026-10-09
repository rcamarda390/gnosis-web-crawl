# Claude Haiku 5.5 on Amazon Bedrock: 1M-Token Context (as of 2026-10-09)

## Bedrock model ID / inference profile for Haiku 5.5

### Takeaway
Haiku 5.5 is listed in the Bedrock catalog as model ID `anthropic.claude-haiku-5-5`. On `bedrock-runtime` (InvokeModel/Converse/Messages) it has no in-Region endpoint and must be called through a geo or global inference profile (`us.`, `eu.`, `au.`, `jp.`, or `global.` + `anthropic.claude-haiku-5-5`). On `bedrock-mantle` the bare ID `anthropic.claude-haiku-5-5` is the documented ID. Official sources agree on the ID; third-party reports say the bare ID fails on runtime.

### Cited Findings
- AWS model card lists model ID `anthropic.claude-haiku-5-5` for `bedrock-runtime` with In-Region endpoint "N/A" and geo profiles `us.anthropic.claude-haiku-5-5`, `eu.anthropic.claude-haiku-5-5`, `au.anthropic.claude-haiku-5-5`, `jp.anthropic.claude-haiku-5-5`, global profile `global.anthropic.claude-haiku-5-5`. For `bedrock-mantle`, model ID `anthropic.claude-haiku-5-5` at `https://bedrock-mantle.{region}.api.aws/anthropic/v1/messages`; geo and global IDs N/A. — [AWS Bedrock model card, Claude Haiku 5.5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html) (page undated in scrape; model launch date stated as October 7, 2026)
- Anthropic's Bedrock page lists Claude Haiku 5.5 as `anthropic.claude-haiku-5-5` in its "Supported models" table, with an "[See Access]" access note rather than "Open". — [Claude in Amazon Bedrock, Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock) (cached 2026-10-09)
- Anthropic's Haiku 5.5 migration guide: Bedrock ID is `anthropic.claude-haiku-5-5`; Claude API ID is `claude-haiku-5-5`; the ID is fixed with no date suffix and no alias. — [Haiku 5.5 migration guide](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide) (cached 2026-10-09)
- AWS Bedrock Haiku 5.5 blog's sample code uses `global.anthropic.claude-haiku-5-5` on `bedrock-runtime` for InvokeModel, Converse, and the Anthropic SDK pointed at `https://bedrock-runtime.us-east-1.amazonaws.com/anthropic`. — [Introducing Claude Haiku 5.5 on AWS](https://aws.amazon.com/blogs/machine-learning/introducing-claude-haiku-5-5-on-aws/) (AWS blog; date consistent with Oct 2026 launch, exact date not visible in excerpt)
- Model availability: "available today ... through the US Geo CRIS (us.), EU Geo CRIS (eu.), AU Geo CRIS (au.), JP Geo CRIS (jp.) and Global CRIS (global.) inference profiles on bedrock-runtime. In AWS GovCloud (US), it's available on both the bedrock-runtime and bedrock-mantle endpoints." — [Introducing Claude Haiku 5.5 on AWS](https://aws.amazon.com/blogs/machine-learning/introducing-claude-haiku-5-5-on-aws/). No APAC inference profile is listed in the AWS model card.
- AWS "What's new" post: "Posted on: Oct 7, 2026," Claude Haiku 5.5 is available on Amazon Bedrock and Claude Platform on AWS. — [AWS What's New, Claude Haiku 5.5](https://aws.amazon.com/about-aws/whats-new/2026/10/claude-haiku-5-5-aws/)
- Third party (GitHub, unverified against AWS): one Japanese-language PR reports that calling the bare model ID on runtime is rejected with an on-demand throughput error; a WebSearch summary says the same. Not independently confirmed here. — [Pi 1.1.0 PR, qaml-ai/run #77](https://github.com/qaml-ai/run/pull/77) (search result only; contents not fetched)
- Third party: an AWS CDK issue reports no foundation-model constant for Haiku 5.5 in the CDK library, so users must set the model ID and cross-region support manually. — [aws/aws-cdk #38994](https://github.com/aws/aws-cdk/issues/38994) (search result only; not fetched)

### Inferences
- The "expected form" in the research brief is confirmed: `anthropic.claude-haiku-5-5` is the base ID; `us./eu./au./jp./global.` prefixes are the runtime inference profiles.
- Code calling Bedrock runtime should use a profile ID, not the bare ID. Code calling the Mantle endpoint should use the bare ID. This is an inference from the model-card table, not a stated rule.

### Gaps
- The AWS model card scrape does not show a separate "Mantle-only" note on Haiku 5.5 access criteria. Anthropic's page says access is "See Access" (not open to all customers) and points to the Bedrock model-access console; the exact criteria for Haiku 5.5 were not retrieved.
- I did not verify the bare-ID rejection behavior myself (no AWS credentials in this environment).

---

## Max input context Bedrock exposes for Haiku 5.5

### Takeaway
Bedrock's own model card lists the context window as 1M tokens (max output 128K) for Haiku 5.5. The 200K figure in the brief does not apply to this model on either Bedrock or the Claude API.

### Cited Findings
- "Context window: 1M tokens. Max output tokens: 128K." Knowledge cutoff June 2026. Model launch date October 7, 2026. Model lifecycle: Active. — [AWS Bedrock model card, Claude Haiku 5.5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)
- Anthropic's Haiku 5.5 overview lists Context window 1M tokens, Max output 128K, Released October 7, 2026, Platforms: Claude API, Amazon Bedrock, Google Cloud, Microsoft Foundry, Claude Platform on AWS. — [Claude Haiku 5.5 overview, Claude Platform Docs](https://platform.claude.com/docs/en/models/haiku-5-5/overview) (cached 2026-10-09)
- Anthropic's context-window page: "Claude ... Haiku 5.5 ... have a 1M-token context window." "For every model with a 1M-token context window, 1M is the default: you don't need a beta header ... except on Claude Haiku 5.5, where prompts over 100,000 tokens cost more." Long-context pricing is a pricing note, not a window limit. — [Context windows, Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/context-windows) (fetched 2026-10-09 via WebFetch)
- Anthropic's Bedrock page's model table does not list a separate context size; it defers to the Models overview. — [Claude in Amazon Bedrock](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock)
- Third party, consistent: OpenRouter lists Haiku 5.5 with a 1M-token context window; llm-stats and a DEV/Developers Digest write-up say the same. — [OpenRouter, Claude Haiku 5.5](https://openrouter.ai/anthropic/claude-haiku-5.5) (search excerpt)
- Historical contrast (not Haiku 5.5): Bedrock's 1M context for Sonnet 4 / 4.5 required the beta header `context-1m-2025-08-07` in `anthropic_beta`; the AWS re:Post and AWS Builder pages describe this. — [AWS re:Post, Sonnet 4.5 1M context](https://repost.aws/questions/QU636ll_JOQxmoTp9kQblG2Q/how-do-i-enable-the-1m-context-window-for-claude-sonnet-4-5-on-amazon-bedrock) (search excerpt, third-party/community; undated)

### Inferences
- Because both the Bedrock model card and Anthropic docs state 1M and say 1M is the default for these models, Haiku 5.5 on Bedrock should be treated as 1M without any beta header.

### Gaps
- I found no official statement that Bedrock enforces a smaller effective limit for Haiku 5.5. No live request was made, so the 1M figure is documented, not measured.
- Whether `context-1m-2025-08-07` is accepted or ignored when sent to Haiku 5.5 was not verified. Do not send it unless tested.

---

## Beta header, model-ID suffix, or request parameter for 1M context on Bedrock

### Takeaway
No beta header and no model-ID suffix (such as `[1m]`) is documented for Haiku 5.5 on Bedrock. The 1M window is the default. The only beta values in the AWS model card are for computer use, compaction, and (for Haiku 5.5's 300K Batch output) the Anthropic-side beta header.

### Cited Findings
- Anthropic: "For every model with a 1M-token context window, 1M is the default: you don't need a beta header." — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- AWS model card beta values for Haiku 5.5: computer use `computer_20251124` with beta header `computer-use-2025-11-24` (runtime and mantle); compaction on runtime with beta value `compact-2026-09-04`. No context-window beta value is listed. — [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)
- Anthropic: on Claude API, Haiku 5.5 supports 300K max output on the Message Batches API with beta header `output-300k-2026-03-24`. This is Batch-only and not a context-window header. — [Haiku 5.5 overview](https://platform.claude.com/docs/en/models/haiku-5-5/overview)
- Anthropic: Haiku 5.5's `max_tokens` can be 128K. "A single request can generate up to 128k output tokens." — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- Model-ID suffix: none documented for Bedrock. The Haiku 5.5 ID is fixed (`anthropic.claude-haiku-5-5`) with no date suffix (per Anthropic migration guide). No `[1m]` suffix was found in any Bedrock source. The `[1m]` suffix is a Claude Code convention and was not checked against the Claude Code Bedrock docs in this run.

### Inferences
- Request-side: a Haiku 5.5 Bedrock call needs only the model ID, `max_tokens`, and messages. No `anthropic_beta` field is required for 1M.
- Haiku 5.5 rejects `temperature`, `top_p`, and `top_k` (other than the defaults). This is an Anthropic-documented constraint; the Bedrock model card does not restate it. Source: [Haiku 5.5 migration guide](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide).

### Gaps
- Whether the Bedrock Messages endpoint accepts `anthropic_beta` on Haiku 5.5 at all was not tested.
- Claude Code's Bedrock setup (and any `[1m]` convention it uses) was not checked; the brief's example suffix is unverified for Bedrock.

---

## Endpoint differences (Messages on Mantle vs InvokeModel/Converse on runtime) and Bedrock limitations vs direct API

### Takeaway
Both endpoints support the Messages API for Haiku 5.5. Mantle is the Anthropic-native Messages path (`/anthropic/v1/messages`) with bare-ID calls; runtime is the InvokeModel/Converse path that needs an inference profile. Bedrock omits several features that the direct API supports (structured outputs, server-side tools, Files API, Message Batches, Priority Tier for Haiku 5.5, and the computer-use toolset).

### Cited Findings
- Endpoints: `bedrock-runtime` supports Messages, Converse, Invoke, and Responses; `bedrock-mantle` supports Messages, Responses, Chat Completions, Converse, and Invoke. Count tokens is supported on Mantle but not on runtime. — [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)
- Anthropic's Bedrock page example (Mantle): `AnthropicBedrockMantle(aws_region="us-east-1")` with `model="anthropic.claude-opus-5-5"` (bare ID). It states the endpoint is `https://bedrock-mantle.{region}.api.aws/anthropic/v1/messages` and that this endpoint "uses standard SSE streaming and the same request body shape as Anthropic's first-party API," unlike the InvokeModel-based integration. — [Claude in Amazon Bedrock](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock). Note: the example model is Opus 5.5, not Haiku; the same bare-ID form is in the Haiku row of that page's table.
- The AWS blog's Anthropic-SDK sample uses `base_url="https://bedrock-runtime.us-east-1.amazonaws.com/anthropic"` with `global.anthropic.claude-haiku-5-5` (runtime path). — [AWS blog](https://aws.amazon.com/blogs/machine-learning/introducing-claude-haiku-5-5-on-aws/)
- Bedrock features NOT supported (Anthropic Bedrock page): structured outputs; input sources (URL image/document sources, Files API); server-side tools (code execution, web search, web fetch, advisor); agent infrastructure (Agent Skills, MCP connector, programmatic tool calling); Message Batches, Models, Admin, Compliance, Usage/Cost API endpoints; Claude Managed Agents; server-side `fallbacks` parameter; `computer_toolset_20260801` and `browser_toolset_20260801` (beta computer-use tool versions remain available). — [Claude in Amazon Bedrock](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock)
- AWS model card confirms structured outputs as "Not Supported" on both runtime and mantle. Prompt caching (implicit and explicit) is supported on both; explicit caching min 512 tokens per checkpoint, max 4 checkpoints, TTL 5 min or 1 hour. Response streaming supported on both; Guardrails supported on runtime only. — [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)
- Priority Tier: Anthropic's migration guide says "Priority Tier is not supported on Claude Haiku 5.5" (first-party context, not Bedrock-specific). The AWS model card lists Priority as a Bedrock service tier generally (`"service_tier": "priority"`) but does not state Haiku 5.5 support. Treat Bedrock Priority for Haiku 5.5 as unconfirmed. — [Haiku 5.5 migration guide](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide); [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)
- Thinking/API behaviors (Anthropic docs, apply to the model regardless of platform): adaptive thinking on by default; `thinking: {"type": "enabled", "budget_tokens": N}` returns 400; temperature must be 1 and top_p 0.99 if sent; prefill (ending on assistant turn) returns 400; thinking blocks are account-bound (replayed through another account, the block is dropped). — [Haiku 5.5 migration guide](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide)
- Refusals: Haiku 5.5 "has no server-side fallback"; handle `stop_reason: "refusal"` client-side. — [Haiku 5.5 migration guide](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide)
- Computer use: AWS model card lists `computer_20251124` with beta `computer-use-2025-11-24` on runtime and mantle. Anthropic's migration guide says on the Claude API and Google Cloud, Haiku 5.5 supports computer use only via `computer_toolset_20260801`, and Bedrock does not have that toolset. These two statements are in tension for Bedrock; the AWS card is the Bedrock-specific source. — [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html); [Haiku 5.5 migration guide](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide)
- Compaction: AWS model card lists compaction on runtime only, beta value `compact-2026-09-04`. Not listed for mantle. — [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)
- Quotas (Bedrock Claude, general, not Haiku-specific): default 2M input TPM; request up to 5M input TPM and 500K output TPM. — [Claude in Amazon Bedrock](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock)
- Pricing (incidental, for completeness): Haiku 5.5 is $0.10 / $0.50 per MTok for prompts up to 100K, rising to $0.50 / $2.50 above 100K; Bedrock bills it through AWS Marketplace. — [Claude Haiku 5.5 overview](https://platform.claude.com/docs/en/models/haiku-5-5/overview); [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)

### Inferences
- Practical choice: for a 1M-context Haiku 5.5 workload on Bedrock, use the Messages API via Mantle with the bare ID, or runtime with `global.` / `us.` profiles. Structured outputs are unavailable on either, so use tools with enum fields for classification output.
- Prompt-caching minimums and TTLs on Bedrock were not compared with the first-party API.

### Gaps
- Anthropic's first-party minimum cacheable prompt size for Haiku 5.5 was not retrieved, so the 512-token Bedrock minimum cannot be compared.
- No direct test of Bedrock behavior for Haiku 5.5 (no AWS account in this environment).
- The `computer_20251124` vs. toolset discrepancy for Bedrock is unresolved.

---

## Source dates and verification status

- Official sources fetched 2026-10-09 (cache timestamps): Anthropic Bedrock page (cached 2026-10-09T04:44Z), Haiku 5.5 overview (cached 2026-10-09T15:23Z), Haiku 5.5 migration guide (cached 2026-10-09T15:23Z), AWS model card (scraped, cache date not shown; launch date October 7, 2026), AWS What's New (cached 2026-10-09T06:16Z; posted Oct 7, 2026), Context windows (WebFetch 2026-10-09).
- Official-doc facts above: model ID, 1M context, no beta header needed, Mantle endpoint form, Bedrock feature exclusions, and inference-profile list.
- Third-party (not official, do not treat as authoritative): OpenRouter 1M listing; Developers Digest and llm-stats listings; DEV Classmethod Japanese write-up (price); GitHub PRs and issues (bare-ID error report, CDK constant); WebSearch summary of bare-ID error.
- Not verified: live API behavior on Bedrock for Haiku 5.5 at 200K+ input; whether an `anthropic_beta` value is harmless or rejected on Haiku 5.5; Claude Code `[1m]` handling on Bedrock; Bedrock Priority for Haiku 5.5; Bedrock access criteria for Haiku 5.5.
- Fetch failure: the Anthropic Bedrock/Haiku/context pages were retrieved through Firecrawl and WebFetch; one Firecrawl scrape hit a rate limit and was re-fetched via WebFetch successfully.

## Bottom line for the requester
- Bedrock model ID: `anthropic.claude-haiku-5-5` (catalog ID). Runtime calls need `global.anthropic.claude-haiku-5-5` or `us./eu./au./jp.` profiles; Mantle calls use the bare ID.
- Context: 1M tokens, per AWS's own model card and Anthropic's docs. Not 200K.
- Beta header or suffix for 1M: none required. 1M is the default for Haiku 5.5. Do not copy the Sonnet 4/4.5 `context-1m-2025-08-07` beta header onto Haiku 5.5 without testing.
- Bedrock gaps vs direct API: no structured outputs, no server-side tools, no Files API or URL sources, no Message Batches, no computer-use toolset, Priority for Haiku 5.5 unconfirmed on Bedrock.
