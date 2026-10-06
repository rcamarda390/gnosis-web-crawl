---
title: "Adding a new provider: Final Pre-Submission Checklist"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Adding a new provider: Final Pre-Submission Checklist."
relates_to: ["bifrost-contributing-adding-a-provider", "bifrost-contributing-adding-a-provider-21"]
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Adding a new provider: Final Pre-Submission Checklist.

## Final Pre-Submission Checklist

Before creating a pull request, verify everything is complete:

**Provider Implementation**:

* ✅ Provider code follows file structure conventions
* ✅ All supported features implemented correctly
* ✅ Error handling properly converts to `schemas.BifrostError`
* ✅ OpenAI handlers used if provider is compatible
* ✅ Code is well-commented and documented

**Tests**:

* ✅ Test file created: `[provider_name]_test.go`
* ✅ All supported scenarios enabled
* ✅ All unsupported scenarios disabled
* ✅ Tests pass locally with valid API key
* ✅ Tests skip gracefully without API key
* ✅ Appropriate models configured

**Schema & Core**:

* ✅ Provider added to `core/schemas/bifrost.go` (ModelProvider type + arrays)
* ✅ Provider registered in `core/bifrost.go` (import + case)

**UI Integration**:

* ✅ All 7 UI files updated (config.ts, icons.tsx, logs.ts, etc.)
* ✅ Provider icon looks good and is recognizable
* ✅ Model placeholders are helpful examples

**CI/CD**:

* ✅ Environment variables added to workflow files
* ✅ API key secret name follows convention

**Documentation**:

* ✅ Provider-specific parameters documented (if any)
* ✅ Example usage added (optional but helpful)
* ✅ Any special setup instructions noted

***

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
