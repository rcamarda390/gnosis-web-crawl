---
title: "Commands: Output, timeouts, and exit codes"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/cli/commands.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Commands: Output, timeouts, and exit codes."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-cli-commands.md
---

# Commands

> Source: https://docs.getbifrost.ai/quickstart/cli/commands.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Commands: Output, timeouts, and exit codes.

## Output, timeouts, and exit codes

* --output table|json|yaml|raw selects the format. table fits the terminal and shows at most eight columns; use json or yaml for complete responses and automation.
* --timeout (default 30s) limits a buffered request, or only the wait for response headers on a streaming request.
* --quiet suppresses successful output, and --debug prints request diagnostics.
* Exit codes: 0 success, 1 general or usage error, 3 authentication or authorization failure, 4 not found, 5 conflict, 6 timeout or gateway unavailable.

Generate shell completion with bifrost completion bash|zsh|fish.

## Next steps

> [card] [Contexts and credentials](by-subject/bifrost/quickstart/bifrost-quickstart-cli-contexts.md)
>
> Work across environments and configure CI.

> [card] [Troubleshooting](by-subject/bifrost/quickstart/bifrost-quickstart-cli-troubleshooting.md)
>
> Fix common authentication, context, and agent errors.
