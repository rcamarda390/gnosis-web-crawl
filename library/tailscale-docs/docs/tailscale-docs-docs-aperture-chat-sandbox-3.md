---
title: "Chat sandbox: Known limitations"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/chat-sandbox.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Chat sandbox: Known limitations."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-chat-sandbox.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-chat-sandbox-2.md
---

# Chat sandbox

> Source: https://tailscale.com/docs/aperture/chat-sandbox.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Chat sandbox: Known limitations.

## Known limitations

* No state between conversations: Each conversation starts with a fresh environment. The assistant cannot access files or packages from a previous conversation. If you need to continue work, upload the relevant files to a new conversation.
* Large command output is truncated: Commands that produce more than 1 MiB of output are truncated. The assistant can work around this by redirecting output to a file and inspecting specific sections.
* HTML previews are restricted: Previewed HTML files cannot load external scripts or stylesheets, use localStorage or sessionStorage, or access browser APIs that require a full origin. Interactive web applications that depend on these features will not work in the preview.
* No GPU access: The environment does not have GPU hardware. Tasks that require GPU acceleration, such as training large machine learning models, are not supported.

## Related

* [Enable the chat sandbox][docs-enable-sandbox] for step-by-step setup instructions.
* [Sandbox reference][docs-sandbox-reference] for tool parameters, size limits, timeouts, and error messages.
* [Manage sandbox operations][docs-manage-sandbox] for monitoring and other operational tasks.
* [Troubleshoot sandbox issues][docs-troubleshoot-sandbox] for diagnosing common problems.

[docs-enable-sandbox]: /docs/aperture/how-to/enable-sandbox

[docs-manage-sandbox]: /docs/aperture/how-to/manage-sandbox

[docs-sandbox-reference]: /docs/aperture/reference/sandbox

[docs-troubleshoot-sandbox]: /docs/aperture/troubleshooting/sandbox
