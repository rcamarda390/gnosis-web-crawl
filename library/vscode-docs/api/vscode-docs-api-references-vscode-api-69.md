---
title: "VS Code API: window (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-68.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-70.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 2).

## window (cont. 2)

<a name="window.visibleNotebookEditors"></a><span class="ts" id=2878 data-target="#details-2878" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">visibleNotebookEditors</span><span>: </span>readonly <a class="type-ref" href="#NotebookEditor">NotebookEditor</a>[]</span>
<div class="details collapse" id="details-2878">
<div class="comment"><p>The currently visible <a href="#NotebookEditor">notebook editors</a> or an empty array.</p>
</div>
</div>

<a name="window.visibleTextEditors"></a><span class="ts" id=2871 data-target="#details-2871" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">visibleTextEditors</span><span>: </span>readonly <a class="type-ref" href="#TextEditor">TextEditor</a>[]</span>
<div class="details collapse" id="details-2871">
<div class="comment"><p>The currently visible editors or an empty array.</p>
</div>
</div>

#### Events

<a name="window.onDidChangeActiveColorTheme"></a><span class="ts" id=2896 data-target="#details-2896" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeActiveColorTheme</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#ColorTheme">ColorTheme</a>&gt;</span>
<div class="details collapse" id="details-2896">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the active color theme is changed or has changes.</p>
</div>
</div>

## window (cont. 3)

<a name="window.onDidChangeActiveNotebookEditor"></a><span class="ts" id=2881 data-target="#details-2881" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeActiveNotebookEditor</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#NotebookEditor">NotebookEditor</a> &#124; <span class="type-intrinsic">undefined</span>&gt;</span>
<div class="details collapse" id="details-2881">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the <a href="#window.activeNotebookEditor">active notebook editor</a>
has changed. <em>Note</em> that the event also fires when the active editor changes
to <code>undefined</code>.</p>
</div>
</div>

<a name="window.onDidChangeActiveTerminal"></a><span class="ts" id=2886 data-target="#details-2886" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeActiveTerminal</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#Terminal">Terminal</a> &#124; <span class="type-intrinsic">undefined</span>&gt;</span>
<div class="details collapse" id="details-2886">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the <a href="#window.activeTerminal">active terminal</a>
has changed. <em>Note</em> that the event also fires when the active terminal changes
to <code>undefined</code>.</p>
</div>
</div>
