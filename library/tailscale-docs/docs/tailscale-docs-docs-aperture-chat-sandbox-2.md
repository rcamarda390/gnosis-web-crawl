---
title: "Chat sandbox: File preview support"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/chat-sandbox.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Chat sandbox: File preview support."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-chat-sandbox.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-chat-sandbox-3.md
---

# Chat sandbox

> Source: https://tailscale.com/docs/aperture/chat-sandbox.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Chat sandbox: File preview support.

## File preview support

When the assistant shares a file, the chat interface renders it based on its type. Some file types display inline, while others are available as downloads.

| File type                                              | Behavior                                         |
| ------------------------------------------------------ | ------------------------------------------------ |
| Images (PNG, JPG, GIF, WebP)                           | Inline image                                     |
| SVG                                                    | Inline image (scripts sandboxed)                 |
| PDF                                                    | Inline PDF viewer                                |
| HTML                                                   | Sandboxed inline preview (no external resources) |
| Markdown                                               | Rendered inline                                  |
| Text and code files                                    | Syntax-highlighted with line numbers             |
| Video                                                  | Inline playback                                  |
| Audio                                                  | Inline playback                                  |
| All other types (Office documents, archives, binaries) | Download only                                    |

Source files such as .jsx, .tsx, and .mermaid are shown as syntax-highlighted text. The chat interface does not execute React components or render Mermaid diagrams.

> Warning:
>
> HTML previews run in a restricted environment. They can execute inline scripts, but they cannot load external resources, use browser storage (localStorage or sessionStorage), or access data from other pages. If you need full interactivity, download the HTML file and open it in your browser.

## Limits

The following limits apply to the sandbox:

| Limit                        | Value                                                       |
| ---------------------------- | ----------------------------------------------------------- |
| Sandbox execution capacity   | 5 GiB combined uploads and outputs                          |
| Command timeout              | 10 minutes per command                                      |
| Output per command           | 1 MiB (truncated with notice if exceeded)                   |
| File upload size             | 25 MiB per file the model can read, 500 MiB for other files |
| Attachments per conversation | 20 uploaded files                                           |

Separate storage quotas can apply before the sandbox reaches its execution capacity:

* 500 MiB of saved files per conversation
* 1 GiB of new file storage per user over a rolling 24 hours
* 10 GiB of new file storage per gateway over a rolling 24 hours

Aperture rejects uploads that exceed a quota and might not save generated files. Refer to the [sandbox reference][docs-sandbox-reference] for details.

Upload limits depend on how the assistant reads the file:

* 25 MiB for files sent to the model with your message: JPEG, PNG, GIF, WebP, PDF, plain text, and supported office documents.
* 500 MiB for all other files, including video, audio, and archives. The model receives a placeholder and uses sandbox commands to work with the file.

The 20-attachment limit applies across the conversation, not per message. Uploading in smaller batches does not increase it. The next upload fails with You can add at most 20 attachments to a conversation. Please select fewer attachments.

The separate 20-path limit on aperture_present_files controls how many output files the assistant can share in one call.
