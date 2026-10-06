---
title: "Quickstart: 4. Check your savings"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/quickstart.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Quickstart: 4. Check your savings."
relates_to: ["headroom-docs-content-docs-quickstart"]
---

# Quickstart

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/quickstart.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Quickstart: 4. Check your savings.

## 4. Check your savings

<Tabs groupId="lang" items={['TypeScript', 'Python']}>
<Tab value="TypeScript">
```ts twoslash
const result = {
  tokensBefore: 45000,
  tokensAfter: 4500,
  tokensSaved: 40500,
  // compressionRatio is tokensAfter / tokensBefore, so savings is 1 - ratio.
  compressionRatio: 0.1,
  transformsApplied: ['smart_crusher', 'cache_aligner'],
  messages: [],
  ccrHashes: [],
  compressed: true,
};
// ---cut---
console.log(`Tokens before: ${result.tokensBefore}`);
console.log(`Tokens after:  ${result.tokensAfter}`);
console.log(`Tokens saved:  ${result.tokensSaved}`);
console.log(`Compression:   ${((1 - result.compressionRatio) * 100).toFixed(0)}%`);
console.log(`Transforms:    ${result.transformsApplied.join(', ')}`);
```

Example output:

```
Tokens before: 45000
Tokens after:  4500
Tokens saved:  40500
Compression:   90%
Transforms:    smart_crusher, cache_aligner
```
</Tab>
<Tab value="Python">
```python
print(f"Tokens before: {result.tokens_before}")
print(f"Tokens after:  {result.tokens_after}")
print(f"Tokens saved:  {result.tokens_saved}")
print(f"Compression:   {result.compression_ratio:.0%}")
print(f"Transforms:    {result.transforms_applied}")
```

Example output:

```
Tokens before: 45000
Tokens after:  4500
Tokens saved:  40500
Compression:   90%
Transforms:    ['smart_crusher', 'cache_aligner']
```
</Tab>
</Tabs>

## Alternative: proxy mode (zero code changes)

<Callout type="info" title="Using Claude Code inside VS Code?">
Run `headroom wrap vscode-claude`, reload the VS Code window once, and keep the
wrapper running while you use the official Claude Code extension. See the
[complete VS Code Claude Code guide](/docs/vscode-claude-code) for verification,
undo steps, custom profiles, and remote development.
</Callout>

If you do not want to change any code, run Headroom as a proxy and point your existing client at it:

```bash
# Start the proxy
headroom proxy --port 8787

# Point Claude Code at it
ANTHROPIC_BASE_URL=http://localhost:8787 claude

# Or any OpenAI-compatible client
OPENAI_BASE_URL=http://localhost:8787/v1 your-app
```

All requests flow through Headroom automatically. Check savings at any time:

```bash
curl http://localhost:8787/stats
# {"requests_total": 42, "tokens_saved_total": 125000, ...}
```

## What gets compressed

The biggest savings come from tool outputs -- search results, database rows, log files, API responses. Headroom auto-detects the content type and routes it to the best compressor. No configuration needed.

| Content type | Compressor | Typical savings |
|---|---|---|
| JSON arrays | SmartCrusher | varies with array size and redundancy |
| Source code | CodeCompressor | opt-in; disabled by default |
| Build/test logs | LogCompressor | varies with log verbosity |
| Search results | SearchCompressor | varies with result set size |
| Plain text | Kompress | varies with redundancy |

Savings depend heavily on how repetitive the content is -- see
[Benchmarks](/docs/benchmarks) for measured numbers on real workloads.

## Next steps

<Cards>
  <Card title="Installation" href="/docs/installation" />
  <Card title="Proxy Server" href="/docs/proxy" />
  <Card title="How Compression Works" href="/docs/how-compression-works" />
  <Card title="Configuration" href="/docs/configuration" />
</Cards>
