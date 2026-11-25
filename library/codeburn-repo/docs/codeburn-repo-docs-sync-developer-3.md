---
title: "Sync — Developer Documentation: Span attributes (cont. 2)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/sync/DEVELOPER.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Sync — Developer Documentation: Span attributes (cont. 2)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-sync-developer.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-sync-developer-2.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-sync-developer-4.md
---

# Sync — Developer Documentation

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/sync/DEVELOPER.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Sync — Developer Documentation: Span attributes (cont. 2).

## Span attributes (cont. 2)

ai.project is optional. Usage spans include it only when CodeBurn can derive
one safe basename from a provider-recorded absolute working directory.
Attribution spans derive it only from the normalized git.repo; PR-only
evidence omits it. Receivers must group a missing project as unattributed and
must not require the field. When usage and attribution spans for one trace carry
different safe basenames (for example, a fork checkout whose directory name
differs from the upstream repository), the attribution span's normalized
git.repo basename is authoritative for project aggregation. The usage cwd
basename is provisional; receivers must not count both as separate projects.

ai.output_tokens is the billable output total. For providers that meter
reasoning separately from response tokens, CodeBurn includes that reasoning in
this field; providers whose response count already includes reasoning are left
unchanged.

## Sent-Ledger

Client-side deduplication source of truth at ~/.cache/codeburn/sync-ledger.json.

Format: JSON array of { key: string, ts: string } objects.

Push logic: collect all calls in window → subtract ledger entries → send remainder → append to ledger on success.

Pruning: entries older than 6 months removed on every push.

Why not a watermark? Timestamp watermarks silently skip late-arriving calls (long sessions, providers that update rows). The ledger is exact.

### Partial success

OTLP returns partial_success.rejected_spans in the response body. Because OTLP does not identify *which* spans were rejected, the client ledgers nothing for a partially-rejected batch — the entire batch retries on the next push. This is safe: span IDs are deterministic (derived from the deduplication key), so servers that store by span ID treat re-sent spans as idempotent upserts.

### Rate limiting (429)

A push runs to completion — there is no routine per-push cap (only a 50,000-call safety valve). Server rate limits are the intended brake:

- On HTTP 429 the client honors Retry-After (delta-seconds or HTTP-date), capped at 120 seconds per wait, defaulting to 5 seconds when the header is absent
- The same batch is retried up to 3 consecutive times; if the server is still rate-limiting after that, the push stops and the remaining (unledgered) calls are sent on the next push
- On 401 or 5xx the push stops immediately with the same resume-on-next-push behavior

### Server contract

The backend must implement:

1. GET {baseUrl}/.well-known/codeburn-export.json — returns the discovery doc (public, no auth)
2. POST {baseUrl}{traces_path} — accepts OTLP/HTTP JSON with Bearer token
   - Validate JWT (issued by the configured IdP)
   - Derive developer identity from token's sub claim
   - Accept startTimeUnixNano up to 6 months in the past
   - Return standard OTLP response body

No PII is included in the payload. The server derives identity solely from the authenticated token.
