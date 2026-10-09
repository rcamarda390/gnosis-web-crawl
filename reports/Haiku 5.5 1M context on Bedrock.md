# Bedrock gives Haiku 5.5 its 1M window with no header

Yes. Claude Haiku 5.5 is on Amazon Bedrock with a **1M-token context window** and a **128K max output**, per both [AWS's model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html) and [Anthropic's overview](https://platform.claude.com/docs/en/models/haiku-5-5/overview). The Bedrock model ID is **`anthropic.claude-haiku-5-5`**, but on `bedrock-runtime` that bare ID has no in-Region endpoint, so callers must use a **`global.` or `us.`/`eu.`/`au.`/`jp.` inference profile**. Anthropic's docs say 1M is the default for these models and no beta header is needed, so no `context-1m` header or `[1m]` suffix should be sent. The 200K figure in the brief does not apply. The 1M figure is documented, not measured: no live request was made, and the Bedrock per-MTok rates were not verified from an AWS source. The direct API charges **$0.10/$0.50 per MTok up to 100K prompt tokens and $0.50/$2.50 above 100K**, and the Bedrock tier structure is assumed to match but is unconfirmed. Haiku 5.5 is also gated per account ("See Access" on Anthropic's page), so confirm model access in the console before building on it.

## The 1M window is the default, not a flag

Anthropic's [context-window page](https://platform.claude.com/docs/en/build-with-claude/context-windows) states that "for every model with a 1M-token context window, 1M is the default: you don't need a beta header," and names Haiku 5.5 among them. AWS's card lists "Context window: 1M tokens" with no context-window beta value. The only beta values on that card are for computer use (`computer-use-2025-11-24`) and compaction (`compact-2026-09-04`, runtime only). The older pattern does not carry over. Bedrock's 1M access for Sonnet 4 and 4.5 required `context-1m-2025-08-07` in `anthropic_beta`, as described in [an AWS re:Post thread](https://repost.aws/questions/QU636ll_JOQxmoTp9kQblG2Q/how-do-i-enable-the-1m-context-window-for-claude-sonnet-4-5-on-amazon-bedrock). That is a community source and it concerns other models. Whether Haiku 5.5 silently ignores that header or rejects it was not tested, so do not send it. The `[1m]` suffix is a Claude Code convention, and how Claude Code handles it on Bedrock was not checked.

## Model ID and region depend on the endpoint

The ID `anthropic.claude-haiku-5-5` appears in Anthropic's [migration guide](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide) and the AWS card as the catalog ID, with no date suffix or alias. On `bedrock-runtime`, the AWS card gives an In-Region endpoint of "N/A" and supports only the geo profiles `us.`, `eu.`, `au.`, and `jp.`, plus `global.`. The [AWS launch post](https://aws.amazon.com/blogs/machine-learning/introducing-claude-haiku-5-5-on-aws/) uses `global.anthropic.claude-haiku-5-5` in its sample code. The Mantle endpoint (`bedrock-mantle`) takes the bare ID at `https://bedrock-mantle.{region}.api.aws/anthropic/v1/messages`, and its only in-Region entry is GovCloud (US-West). Geo routing depends on the source region: a US Geo call from us-east-1 can land in us-east-1, us-east-2, or us-west-2. For data residency, choose the geo profile. For availability, choose `global.`. Anthropic's own page marks some regions as "in-region only," which conflicts with the AWS card for this model. The AWS card is the more specific source, so treat those flags as unconfirmed.

One claim needs a live check. A third-party GitHub PR reports that the bare ID on runtime fails with an on-demand throughput error. That claim was seen only in a search result and was not confirmed. Test it before deciding which form your code uses.

## Several first-party features are missing on Bedrock

The Bedrock feature gaps matter more to most workloads than the window size. Anthropic's [Bedrock page](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock) excludes structured outputs, URL and Files API sources, server-side tools (web search, code execution, web fetch), MCP connector, Message Batches, and the `computer_toolset_20260801` computer-use toolset. The AWS card confirms that structured outputs are not supported on either endpoint and that count-tokens and intelligent prompt routing are not supported on runtime. Prompt caching works on both endpoints, with a 512-token minimum per checkpoint. Priority tier on Haiku 5.5 is not supported on the first-party API, and Bedrock support is unconfirmed.

The computer-use picture is inconsistent. Anthropic's migration guide says Haiku 5.5 uses `computer_toolset_20260801` on the Claude API and Google Cloud, and that Bedrock has no such toolset. The AWS card, however, lists `computer_20251124` with beta `computer-use-2025-11-24` as supported on both Bedrock endpoints. The AWS card is the Bedrock-specific source, but the discrepancy is unresolved. Validate computer use with a real call before relying on either tool version.

For classification output without structured outputs, define tools with enum-valued fields and read the tool-use block.

## Pricing is directional until AWS rates are pulled

Anthropic's [pricing page](https://platform.claude.com/docs/en/about-claude/pricing) gives direct-API rates of $0.10 input and $0.50 output per MTok for prompts up to 100,000 tokens, rising to $0.50 and $2.50 above that, and it states that Haiku 5.5 is excluded from the flat long-context pricing used by other 4.6+ models. The threshold is 100K, not 200K. Anthropic also says that partner clouds such as Bedrock have "independent regional pricing" and refers readers to AWS for those rates. The [AWS pricing page](https://aws.amazon.com/bedrock/pricing/) retrieved in this research has no Haiku 5.5 row, and the AWS card says Haiku 5.5 is billed through AWS Marketplace, not directly as a Bedrock line item.

| Source | Input / output per MTok | Status |
|---|---|---|
| Anthropic direct API, ≤100K prompt | $0.10 / $0.50 | Official |
| Anthropic direct API, >100K prompt | $0.50 / $2.50 | Official |
| OpenRouter, one Bedrock provider row | $0.10 / $0.50 | Third party |
| OpenRouter, two other Bedrock rows | $0.11 / $0.55 | Third party, not labeled by region or profile |
| AWS Bedrock rate for Haiku 5.5 | Not found | Unverified |

The $0.11/$0.55 rows are about 10% above direct, which matches the premium Anthropic states for its regional Claude-in-Bedrock endpoints. Nothing confirms that the premium applies to bedrock-runtime Haiku 5.5, or that geo profiles cost more than global. A DevelopersIO article reports a fivefold increase above 100K on Bedrock, but its full text was not retrieved. Get the authoritative rates from the AWS Price List API or the Bedrock console before budgeting. Batch, Flex, Priority, and Reserved rates are not known.

## Conclusion

For planning purposes, Bedrock is a valid home for a 1M-context Haiku 5.5 workload. Send requests with no beta header, use `global.anthropic.claude-haiku-5-5` for availability or a geo profile for residency, and do not assume structured outputs, server-side tools, or batch processing. The two open decisions are cost and access. The 100K pricing tier is documented only for the direct API, so a large-prompt cost model should assume the direct tier until AWS publishes a Haiku 5.5 row. Access is gated per account, so request model access first. The main verification gap is the absence of a live Bedrock test at 200K or more input tokens. A single run at that size, with logging of the response's usage fields, would settle the window question and the pricing tier together.
