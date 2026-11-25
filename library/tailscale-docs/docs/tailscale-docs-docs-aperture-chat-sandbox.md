---
title: "Chat sandbox"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/chat-sandbox.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Chat sandbox."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-chat-sandbox-2.md
---

# Chat sandbox

> Source: https://tailscale.com/docs/aperture/chat-sandbox.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Chat sandbox.

Last validated Sep 28, 2026

> Note: Aperture chat sandbox is currently in alpha.

\[Missing snippet: contact\_account\_manager.mdx]

The chat sandbox gives the assistant a private Linux environment to run code, edit files, and share downloadable files during a conversation.

After Tailscale enables the sandbox for your Aperture gateway, it starts automatically on the first request that needs it. You do not need to launch a separate environment or select it for each conversation.

## What you can do with the sandbox

The sandbox supports a broad range of tasks:

* Run code and shell commands: Execute Python, Node.js, Go, or shell scripts. Install additional packages with pip, npm, or apt as needed.
* Analyze data and create visualizations: Upload a CSV or spreadsheet and ask the assistant to summarize it, compute statistics, or generate charts.
* Generate documents: Produce reports, presentations (PPTX), Word documents (DOCX), spreadsheets, or any file format the assistant can build with available tools.
* Transform files: Resize images, convert between formats, extract text from PDFs, or process uploaded files in other ways.
* Develop and iterate: Write code across multiple turns, fix errors, rebuild, and refine output.

## How the sandbox works

Each conversation has an isolated Linux environment with development tools, writable storage, and restricted internet access:

* Starts on demand: The environment starts when the assistant first runs a command or creates a file. The first sandbox action in a conversation might take a few extra seconds.
* Provides temporary scratch space: Scratch files and installed packages last only while the environment remains active. Saved uploads and output files remain associated with the conversation.
* Separates conversations: Each conversation has its own environment and cannot access another conversation's files or state.
* Restricts outbound access: The sandbox can reach only approved package registries and source hosts, such as PyPI, npm, Go, Maven, Ubuntu apt, and GitHub.
* Is isolated from your network: Sandbox code cannot access your tailnet or Aperture internal systems.

## Working with files

The sandbox organizes files into three areas with distinct roles:

### Files you upload

When you attach a file to a message, the assistant can read it inside the environment. Uploaded files are read-only from the assistant's perspective. If the assistant needs to modify an uploaded file, it copies the file to its working space first, then works on the copy.

### Working space

The assistant uses a private working directory for dependencies, draft scripts, and builds. You cannot inspect this scratch space, and its contents might disappear between turns.

### Output files

When the assistant finishes a deliverable, it places the file in an output directory and shares it with you. Shared files appear as file cards in the chat. You can preview supported file types inline or download any file.

> Note:
>
> If you upload two files with the same name in a single conversation, the second file replaces the first. Use distinct filenames to avoid overwriting.
