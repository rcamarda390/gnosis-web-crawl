---
title: "VS Code API: window (cont. 8)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 8)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-71.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-73.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 8).

## window (cont. 8)

<a name="window.onDidChangeWindowState"></a><span class="ts" id=2894 data-target="#details-2894" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeWindowState</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#WindowState">WindowState</a>&gt;</span>
<div class="details collapse" id="details-2894">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the focus or activity state of the current window
changes. The value of the event represents whether the window is focused.</p>
</div>
</div>

<a name="window.onDidCloseTerminal"></a><span class="ts" id=2888 data-target="#details-2888" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidCloseTerminal</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#Terminal">Terminal</a>&gt;</span>
<div class="details collapse" id="details-2888">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when a terminal is disposed.</p>
</div>
</div>

<a name="window.onDidEndTerminalShellExecution"></a><span class="ts" id=2892 data-target="#details-2892" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidEndTerminalShellExecution</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TerminalShellExecutionEndEvent">TerminalShellExecutionEndEvent</a>&gt;</span>
<div class="details collapse" id="details-2892">
<div class="comment"><p>This will be fired when a terminal command is ended. This event will fire only when
<a href="https://code.visualstudio.com/docs/terminal/shell-integration">shell integration</a> is
activated for the terminal.</p>
</div>
</div>

## window (cont. 9)

<a name="window.onDidOpenTerminal"></a><span class="ts" id=2887 data-target="#details-2887" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidOpenTerminal</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#Terminal">Terminal</a>&gt;</span>
<div class="details collapse" id="details-2887">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when a terminal has been created, either through the
<a href="#window.createTerminal">createTerminal</a> API or commands.</p>
</div>
</div>

<a name="window.onDidStartTerminalShellExecution"></a><span class="ts" id=2891 data-target="#details-2891" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidStartTerminalShellExecution</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TerminalShellExecutionStartEvent">TerminalShellExecutionStartEvent</a>&gt;</span>
<div class="details collapse" id="details-2891">
<div class="comment"><p>This will be fired when a terminal command is started. This event will fire only when
<a href="https://code.visualstudio.com/docs/terminal/shell-integration">shell integration</a> is
activated for the terminal.</p>
</div>
</div>

#### Functions
