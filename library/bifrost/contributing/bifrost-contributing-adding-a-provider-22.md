---
title: "Adding a new provider: CI/CD Integration"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Adding a new provider: CI/CD Integration."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-21.md
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Adding a new provider: CI/CD Integration.

## CI/CD Integration

After your tests pass locally, ensure they'll run in the CI/CD pipeline:

#### GitHub Actions Setup

Required Secret:
Your provider's API key must be added to GitHub repository secrets by a maintainer:

* Secret name: PROVIDER_NAME_API_KEY (uppercase, underscores)
* Example: HUGGING_FACE_API_KEY, CEREBRAS_API_KEY

Workflow Files:
The API key environment variable should already be added if you followed Step 8 in "Adding to UI". Verify it's present in:

* .github/workflows/pr-tests.yml
* .github/workflows/release-pipeline.yml (4 jobs)

Test Execution:
Tests will automatically run on:

* Pull requests (PR tests workflow)
* Release builds (release pipeline workflow)
* Manual workflow triggers

Skipping Tests:
If the API key secret is not set, your tests will be skipped (not fail) thanks to the t.Skip() check in your test file.

## Final Pre-Submission Checklist

Before creating a pull request, verify everything is complete:

Provider Implementation:

* ✅ Provider code follows file structure conventions
* ✅ All supported features implemented correctly
* ✅ Error handling properly converts to schemas.BifrostError
* ✅ OpenAI handlers used if provider is compatible
* ✅ Code is well-commented and documented

Tests:

* ✅ Test file created: [provider_name]_test.go
* ✅ All supported scenarios enabled
* ✅ All unsupported scenarios disabled
* ✅ Tests pass locally with valid API key
* ✅ Tests skip gracefully without API key
* ✅ Appropriate models configured

Schema & Core:

* ✅ Provider added to core/schemas/bifrost.go (ModelProvider type + arrays)
* ✅ Provider registered in core/bifrost.go (import + case)

UI Integration:

* ✅ All 7 UI files updated (config.ts, icons.tsx, logs.ts, etc.)
* ✅ Provider icon looks good and is recognizable
* ✅ Model placeholders are helpful examples

CI/CD:

* ✅ Environment variables added to workflow files
* ✅ API key secret name follows convention

Documentation:

* ✅ Provider-specific parameters documented (if any)
* ✅ Example usage added (optional but helpful)
* ✅ Any special setup instructions noted
