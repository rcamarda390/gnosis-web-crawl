# Claude Haiku 5.5 on Amazon Bedrock: Regional Availability and Pricing (as of 2026-10-09)

Scope note: the 1M context beta header question is excluded per assignment. Haiku 5.5 launched on Bedrock on 2026-10-07 per the AWS model card. Official AWS pricing for Haiku 5.5 could not be extracted (see Key Question 2).

## Which regions host Haiku 5.5 on Bedrock, and are there regional vs. geo vs. global profiles?

### Takeaway
Haiku 5.5 on `bedrock-runtime` is reachable only through cross-region inference profiles (Geo: `us.`, `eu.`, `au.`, `jp.`; Global: `global.`). The model card marks "In-Region" as not supported in every bedrock-runtime region, and gives no in-region endpoint URL. The only in-region Haiku 5.5 entry is on the `bedrock-mantle` endpoint in GovCloud (US-West).

### Cited Findings
- AWS model card: bedrock-runtime In-Region column is "not supported" for all listed regions; "In-Region endpoint URL: N/A"; Geo IDs `us.anthropic.claude-haiku-5-5`, `eu.anthropic.claude-haiku-5-5`, `au.anthropic.claude-haiku-5-5`, `jp.anthropic.claude-haiku-5-5`; Global ID `global.anthropic.claude-haiku-5-5`. Model ID on bedrock-mantle is `anthropic.claude-haiku-5-5`. — [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html) (undated scrape; page states model launch date October 7, 2026)
- AWS model card, bedrock-runtime Global support: all listed commercial regions are Global-supported, including us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, all eu-* listed, ap-northeast-1/2/3, ap-south-1/2, ap-southeast-1 through -7, ap-east-2, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1, mx-central-1. Not Global-supported: us-gov-west-1 and us-gov-east-1. — [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)
- AWS model card, bedrock-runtime Geo support: Geo is not available in ap-east-2, ap-northeast-2, ap-south-1, ap-south-2, ap-southeast-1, -3, -5, -6, -7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1, mx-central-1. Geo is available in us-east-1/2, us-west-1/2, ca-central-1/west-1, GovCloud West and East, eu-central-1/2, eu-north-1, eu-south-1/2, eu-west-1/2/3, ap-northeast-1/3, ap-southeast-2/4. — [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)
- AWS model card, bedrock-mantle endpoint: In-Region is supported only in us-gov-west-1 (GovCloud West); Geo and Global are not. — [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)
- Geo routing is source-dependent. Example: the US Geo profile routes from us-east-1 to us-east-1, us-east-2, and us-west-2; from us-west-1 it adds us-west-1; from ca-central-1 it routes to ca-central-1 plus the three US regions. EU Geo covers eu-central-1, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-3 (and eu-west-2 from London). AU Geo covers ap-southeast-2 and ap-southeast-4. JP Geo covers ap-northeast-1 and ap-northeast-3. — [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)
- AWS blog (published 2026-10-07): Haiku 5.5 is available through US Geo CRIS (us.), EU Geo CRIS (eu.), AU Geo CRIS (au.), JP Geo CRIS (jp.), and Global CRIS (global.) profiles on bedrock-runtime. GovCloud (US) is available on both bedrock-runtime and bedrock-mantle. — [AWS ML blog](https://aws.amazon.com/blogs/machine-learning/introducing-claude-haiku-5-5-on-aws/); the same statement appears in the [AWS What's New post](https://aws.amazon.com/about-aws/whats-new/2026/10/claude-haiku-5-5-aws/)
- AWS docs "Model support by AWS Region" lists Claude Haiku 5.5 under "Recently added" with date October 7, 2026. — [AWS regional support page](https://docs.aws.amazon.com/bedrock/latest/userguide/models-regions.html)
- Anthropic's Claude-in-Bedrock page (Anthropic-published, undated) says the global endpoint is available for Haiku 5.5, and lists Haiku 5.5 access as "See Access" rather than "Open". — [Anthropic: Claude in Amazon Bedrock](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock)

### Inferences
- For bedrock-runtime, the practical choice is between a Geo profile (data stays within the geography) and the Global profile (no residency constraint). Single-region runtime calls for Haiku 5.5 appear unsupported, based on the model card.
- Anthropic's Claude-in-Bedrock page shows "In-region only" flags for several regions (for example us-east-1, us-east-2, us-west-2, eu-north-1, eu-west-1, ap-northeast-1, ap-southeast-4). That table is not model-specific and describes the Claude-in-Bedrock endpoint. It conflicts with the AWS model card, which shows no in-region support for Haiku 5.5 on bedrock-runtime. The AWS model card is the more specific source for Haiku 5.5, so treat the in-region flags on the Anthropic page as unconfirmed for this model.

### Gaps
- Whether Haiku 5.5 on the bedrock-mantle endpoint has in-region support outside GovCloud. The AWS model card lists only us-gov-west-1.
- Whether the Anthropic page's "In-region only" flags apply to Haiku 5.5. Not resolved by the sources reviewed.
- Haiku 5.5 access criteria: the Anthropic page does not list Haiku 5.5 as "Open" for all customers. Whether it requires a Bedrock model-access request or allowlisting could not be verified from these sources. The AWS console model-access page is the authority and was not reachable.

## What are Bedrock's per-MTok input/output prices for Haiku 5.5, and do they differ by region or inference profile type?

### Takeaway
Official AWS per-MTok pricing for Haiku 5.5 on Bedrock was NOT verified. The AWS pricing page cache I retrieved has no Haiku 5.5 row. The only Bedrock figures I found are third-party: $0.10/$0.50 from one Bedrock provider on OpenRouter, and $0.11/$0.55 from two others. Anthropic says partner clouds (including Bedrock) have independent regional pricing, and states a 10% regional premium for Claude-in-Bedrock endpoints. The 10% premium is not confirmed for Haiku 5.5.

### Cited Findings
- Direct Anthropic API (official): Haiku 5.5 is $0.10/MTok input and $0.50/MTok output for prompts up to 100,000 tokens; $0.50 input and $2.50 output above 100,000 tokens. Cache write 5m $0.125 (≤100K) and $0.625 (>100K); cache write 1h $0.20 and $1.00; cache read $0.01 and $0.05. Batch: $0.05/$0.25 (≤100K) and $0.25/$1.25 (>100K). — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing) (undated; current table). This matches the cached skill table.
- Anthropic pricing page: "Partner-operated platforms (Bedrock and Google Cloud) have independent regional pricing" and refers readers to the AWS pricing page for those prices. — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- AWS model card: Haiku 5.5 "is a third-party model offered and billed through AWS Marketplace. Charges appear on your AWS bill and in AWS Cost Explorer under the model provider (not under Amazon Bedrock). For pricing, see the Amazon Bedrock Pricing page." — [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)
- AWS pricing page (cached copy, undated): the Anthropic table shows only Claude 3.5 Sonnet rows. The page contains a note "Starting October 7, Sonnet 5.5 cache read pricing is reduced by 50%". No Haiku 5.5 row was extracted. — [AWS Bedrock pricing](https://aws.amazon.com/bedrock/pricing/)
- Anthropic's Claude-in-Bedrock page: "Global: dynamic routing across all available regions ... No pricing premium. Regional: ... Regional endpoints carry a 10% pricing premium over global endpoints." This is stated for Claude in Amazon Bedrock (bedrock-mantle endpoint family), not specifically for bedrock-runtime Haiku 5.5. — [Anthropic: Claude in Amazon Bedrock](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock)
- Third-party aggregator OpenRouter (price history Oct 7–9 2026): Amazon Bedrock provider rows for Claude Haiku 5.5 at $0.10 input / $0.50 output (cache read $0.010) with one provider; $0.11 / $0.55 (cache read $0.011) with two others. The page does not label these rows as global, geo, or regional. — [OpenRouter Haiku 5.5](https://openrouter.ai/anthropic/claude-haiku-5.5) (third-party; dated snapshot)

### Inferences
- A $0.11/$0.55 Bedrock row is about 10% above the direct rate. This matches the 10% regional premium Anthropic states for Claude-in-Bedrock. The mapping of these OpenRouter rows to endpoint types is unverified, so this is an inference only.
- The most likely Bedrock base rate for Haiku 5.5 is $0.10/$0.50 per MTok (≤100K prompt), matching the direct API and one third-party provider row. This is unconfirmed by an official AWS source.

### Gaps
- Official Bedrock per-MTok input/output price for Haiku 5.5, for global, geo (us., eu., au., jp.), and any in-region profile. The AWS pricing page was retrieved but its Anthropic table did not include Haiku 5.5. Recommend a live check in the AWS Price List API or the Bedrock pricing page in the console.
- Whether the 10% regional premium applies to Haiku 5.5 on bedrock-runtime. The Anthropic statement is for the Claude-in-Bedrock endpoint family.
- Whether geo (us./eu./au./jp.) profiles carry a premium over global. No source found states this for Haiku 5.5.
- Bedrock pricing for Priority, Flex, Reserved, and Batch service tiers on Haiku 5.5. The model card lists these tiers but gives no prices.
- Claude Platform on AWS bills at standard token rates through AWS Marketplace as CCUs ($0.01 per CCU). This is a separate product from Bedrock and was not analyzed further.

## Any long-context (>200K / 1M) surcharge on Bedrock?

### Takeaway
The surcharge tier for Haiku 5.5 is at 100,000 prompt tokens, not 200K, on the direct API, per Anthropic's official pricing page. The model's context window is 1M tokens on both the direct API and Bedrock. No official Bedrock source confirms whether the 100K tier applies there. A third-party article reports a fivefold increase above 100K tokens on Bedrock, which would match the direct rate.

### Cited Findings
- Anthropic pricing page: "Claude Haiku 5.5 is priced by prompt length: a request whose prompt is over 100,000 tokens pays higher prices. A request's prompt length counts all of its input tokens, including cache reads and cache writes." Other Claude 4.6+ models use standard pricing across the full 1M window, and Haiku 5.5 is explicitly excluded from that rule. — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Anthropic's launch page: Haiku 5.5 is "especially good value when used for tasks with prompts up to 100,000 tokens". — [Anthropic: Introducing Claude Haiku 5.5](https://www.anthropic.com/claude-haiku-5-5)
- AWS model card: Context window 1M tokens; max output 128K. — [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)
- Third-party (DevelopersIO / Classmethod, 2026-10-08 or 09 by relative date): "When prompts exceed 100K tokens the price increases fivefold, but even then, context up to 1M tokens can be handled at 1/4 the unit price of ..." The snippet is truncated; the full article was not retrieved (scrape was rate-limited). — [DevelopersIO](https://dev.classmethod.jp/en/articles/bedrock-claude-haiku-5-5/) (third-party; search excerpt only)
- Third-party direct-API summaries (DataCamp, LiteLLM) report the same 100K threshold and $0.50/$2.50 above-threshold rates as Anthropic. — [DataCamp](https://www.datacamp.com/blog/claude-haiku-5-5); [LiteLLM](https://docs.litellm.ai/blog/claude-haiku-5-5)

### Inferences
- The user's premise of a 200K threshold does not match Haiku 5.5 on the direct API. The threshold is 100K.
- If Bedrock mirrors the direct API, prompts over 100K tokens would cost $0.50 input and $2.50 output per MTok. This is consistent with the DevelopersIO "fivefold" claim, but unverified.

### Gaps
- Official Bedrock confirmation of the >100K tier, and of whether it is region- or profile-dependent.
- No evidence found of any 200K tier for Haiku 5.5 on either the direct API or Bedrock.

## Caveats: limited launch, preview status, or allowlisting?

### Takeaway
No preview or beta label was found for Haiku 5.5 on Bedrock. The model is listed as Active with a launch date of 2026-10-07. Access appears to be governed per model ("See Access"), which may mean an additional request is needed. Several bedrock-runtime features are not supported.

### Cited Findings
- AWS model card: "Model launch date: October 7, 2026"; "Model lifecycle: Active"; legacy period 6 months; "EOL no sooner than: October 7, 2027". — [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)
- AWS model card, bedrock-runtime not supported: Intelligent prompt routing, Count tokens, Structured outputs. Bedrock Guardrails, Knowledge Bases, Agents, and Flows are supported. Computer use is listed as supported on runtime. — [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)
- Anthropic's Claude-in-Bedrock page: Haiku 5.5 access is "See Access". The "Open" list in the same page includes Fable 5.1, Fable 5, Opus 4.8, Sonnet 5, Opus 4.7, and Haiku 4.5, but not Haiku 5.5. The page says "For any other model's current criteria, check Amazon Bedrock model access in the AWS console." — [Anthropic: Claude in Amazon Bedrock](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock)
- AWS model card: Haiku 5.5 is "billed through AWS Marketplace" (see Key Question 2). — [AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-haiku-5-5.html)

### Inferences
- Haiku 5.5 is not listed as "Open" on Anthropic's Bedrock page, so access may be gated per account. The source does not say whether this is a formal allowlist or a standard model-access request.
- The "third-party model billed through AWS Marketplace" wording in the AWS model card differs from the way Anthropic describes Claude-in-Bedrock billing (on the AWS bill). Both point to AWS billing, but the exact invoice path should be checked before a cost-sensitive rollout.

### Gaps
- Whether Haiku 5.5 requires an access request or AWS allowlisting. The AWS console model-access page was not reachable from these sources.
- Whether the Anthropic page's "See Access" entry for Haiku 5.5 corresponds to a limited launch or a standard gated model.

## Source Date Notes
- AWS ML blog and AWS What's New: published 2026-10-07 (blog metadata: publishedTime 2026-10-07T10:52:10-08:00).
- AWS model card: launch date 2026-10-07 stated on page; scrape undated.
- Anthropic pricing and Claude-in-Bedrock pages: undated; current at scrape time (2026-10-09).
- AWS pricing page: cached copy, undated, incomplete for Anthropic models.
- OpenRouter: dated price-history snapshot, Oct 7 to Oct 9 2026 (third-party).
- DevelopersIO, DataCamp, LiteLLM: third-party, dated by relative phrases in search results ("1 day ago", "2 days ago").
