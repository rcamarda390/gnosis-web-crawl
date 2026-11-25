---
title: "VS Code API: window"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-67.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-69.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window.

## window

<div class="comment"><p>Namespace for dealing with the current window of the editor. That is visible
and active editors, as well as, UI elements to show messages, selections, and
asking for user input.</p>
</div>

#### Variables

<a name="window.activeColorTheme"></a><span class="ts" id=2895 data-target="#details-2895" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">activeColorTheme</span><span>: </span><a class="type-ref" href="#ColorTheme">ColorTheme</a></span>
<div class="details collapse" id="details-2895">
<div class="comment"><p>The currently active color theme as configured in the settings. The active
theme can be changed via the <code>workbench.colorTheme</code> setting.</p>
</div>
</div>

<a name="window.activeNotebookEditor"></a><span class="ts" id=2880 data-target="#details-2880" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">activeNotebookEditor</span><span>: </span><a class="type-ref" href="#NotebookEditor">NotebookEditor</a> &#124; <span class="type-intrinsic">undefined</span></span>
<div class="details collapse" id="details-2880">
<div class="comment"><p>The currently active <a href="#NotebookEditor">notebook editor</a> or <code>undefined</code>. The active editor is the one
that currently has focus or, when none has focus, the one that has changed
input most recently.</p>
</div>
</div>

<a name="window.activeTerminal"></a><span class="ts" id=2885 data-target="#details-2885" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">activeTerminal</span><span>: </span><a class="type-ref" href="#Terminal">Terminal</a> &#124; <span class="type-intrinsic">undefined</span></span>
<div class="details collapse" id="details-2885">
<div class="comment"><p>The currently active terminal or <code>undefined</code>. The active terminal is the one that
currently has focus or most recently had focus.</p>
</div>
</div>

## window (cont. 1)

<a name="window.activeTextEditor"></a><span class="ts" id=2870 data-target="#details-2870" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">activeTextEditor</span><span>: </span><a class="type-ref" href="#TextEditor">TextEditor</a> &#124; <span class="type-intrinsic">undefined</span></span>
<div class="details collapse" id="details-2870">
<div class="comment"><p>The currently active editor or <code>undefined</code>. The active editor is the one
that currently has focus or, when none has focus, the one that has changed
input most recently.</p>
</div>
</div>

<a name="window.state"></a><span class="ts" id=2893 data-target="#details-2893" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">state</span><span>: </span><a class="type-ref" href="#WindowState">WindowState</a></span>
<div class="details collapse" id="details-2893">
<div class="comment"><p>Represents the current window&#39;s state.</p>
</div>
</div>

<a name="window.tabGroups"></a><span class="ts" id=2869 data-target="#details-2869" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tabGroups</span><span>: </span><a class="type-ref" href="#TabGroups">TabGroups</a></span>
<div class="details collapse" id="details-2869">
<div class="comment"><p>Represents the grid widget within the main editor area</p>
</div>
</div>

<a name="window.terminals"></a><span class="ts" id=2884 data-target="#details-2884" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">terminals</span><span>: </span>readonly <a class="type-ref" href="#Terminal">Terminal</a>[]</span>
<div class="details collapse" id="details-2884">
<div class="comment"><p>The currently opened terminals or an empty array.</p>
</div>
</div>
