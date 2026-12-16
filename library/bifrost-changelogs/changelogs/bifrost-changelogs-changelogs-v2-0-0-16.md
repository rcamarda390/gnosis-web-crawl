---
title: "v2.0.0: 🐙 Closed GitHub Issues (cont. 10)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: 🐙 Closed GitHub Issues (cont. 10)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-15.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-17.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: 🐙 Closed GitHub Issues (cont. 10).

## 🐙 Closed GitHub Issues (cont. 10)

* fix: backfill upscale output resolution on Replicate from the target/factor params and metrics.resolution_target bands so resolution-tiered pricing bills the real output size
* fix: filter forwarded Accept-Encoding to the codecs CheckAndDecodeBody can decode (gzip, x-gzip, deflate, br, zstd, identity), restrict streaming endpoints to gzip/identity via SetPassthroughHeadersForStreaming, and decode chained content encodings in reverse order
* fix: tool_sync_interval handling: negative values are rejected (the "disable sync" semantic is gone now that the connection checker drives discovery and liveness together), ResolveToolSyncInterval follows the global setting for sub-second values, a fresh per-call checker starts on EnableClient and on a sticky-to-per-call flip, and MCPManager.UpdateToolSyncInterval, ConnectionCheckerManager.SetGlobalInterval/ApplyGlobalInterval/RetimeClient and ClientConnectionChecker.SetHealthyInterval hot-reload the global cadence and re-time running checkers in place; GetMCPConfig carries the stored global interval
* fix: SetClientTools and UpdateClientCredentials replace the MCP tool map instead of maps.Copy-merging into it, so a tool removed upstream is evicted from memory once the database has dropped it
* fix: per-call shared-credential MCP clients (oauth, headers, none) refresh tools synchronously on credential update instead of returning ErrMCPReconnectNotApplicable; disabled per-call clients and per-user auth types keep the sentinel
* fix: park a failed EnableClient dial at Disabled instead of Unstable, add ErrMCPEnableConnectFailed so callers do not roll back the persisted disabled flag, and guard isEnableable on both state and config so the admin can retry
* fix: output_item.done replaces server-side tool item shells (web_search_call, code_interpreter_call, image_generation_call) in the Responses streaming accumulator so their full payload survives

## 🐙 Closed GitHub Issues (cont. 11)

* feat: send s3:// image and document references to Bedrock Converse as the s3Location source member instead of downloading the bytes and re-uploading them - Converse resolves the object itself, which skips a round trip and the 25 MiB inline cap entirely. Image format is derived from the object extension since nothing is fetched and there is no Content-Type to read, and an extension-less object is rejected up front rather than producing an opaque 400
* feat: resolve Vertex URL sources per model family rather than inlining everything - a gs:// URI is now forwarded to Gemini/Gemma as fileData.fileUri (the documented form, resolved under the caller's own project IAM, and the only thing that keeps multi-hundred-MB video inputs viable) and read from Cloud Storage with the request key's own Google credentials for Claude-on-Vertex, which accepts base64 sources only. http(s) is still always fetched: forwarding one was measured against the harness and Vertex rejected every endpoint shape with URL_REJECTED-REJECTED_FC_TOO_MANY_PENDING
* fix: always emit a Gemini candidate carrying its finish reason on generateContent, even when nothing visible was generated - a thinking model that spends its whole output budget before emitting a token is a successful 200 with an empty answer, but Candidates is omitempty, so dropping that candidate produced a body with no candidates key at all and left a lone usageMetadata object that every Gemini-shaped client dereferences blind
* fix: drop payload-free Gemini parts when assembling a candidate - every Part field is omitempty, so such a part marshals to exactly {}; the harness observed one on the wire when a transcription request for an unintelligible tone came back as parts:[{}], where it is noise a client will try to read and it masks the contentless case by making the parts slice look non-empty
