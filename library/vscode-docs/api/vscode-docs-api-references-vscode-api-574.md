---
title: "VS Code API: <a name=\"TerminalEditorLocationOptions\"></a><span class=\"code-item\" id=1956>TerminalEditorLocationOptions</"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalEditorLocationOptions\"></a><span class=\"code-item\" id=1956>TerminalEditorLocationOptions</."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-573.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-575.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalEditorLocationOptions"></a><span class="code-item" id=1956>TerminalEditorLocationOptions</.

## <a name="TerminalEditorLocationOptions"></a><span class="code-item" id=1956>TerminalEditorLocationOptions</span>

<div class="comment"><p>Assumes a <a href="#TerminalLocation">TerminalLocation</a> of editor and allows specifying a <a href="#ViewColumn">ViewColumn</a> and
<a href="#TerminalEditorLocationOptions.preserveFocus">preserveFocus </a> property</p>
</div>

#### Properties

<a name="TerminalEditorLocationOptions.preserveFocus"></a><span class="ts" id=1958 data-target="#details-1958" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-1958">
<div class="comment"><p>An optional flag that when <code>true</code> will stop the <a href="#Terminal">Terminal</a> from taking focus.</p>
</div>
</div>

<a name="TerminalEditorLocationOptions.viewColumn"></a><span class="ts" id=1957 data-target="#details-1957" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">viewColumn</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a></span>
<div class="details collapse" id="details-1957">
<div class="comment"><p>A view column in which the <a href="#Terminal">terminal</a> should be shown in the editor area.
The default is the <a href="#ViewColumn.Active">active</a>. Columns that do not exist
will be created as needed up to the maximum of <a href="#ViewColumn.Nine">ViewColumn.Nine</a>.
Use <a href="#ViewColumn.Beside">ViewColumn.Beside</a> to open the editor to the side of the currently
active one.</p>
</div>
</div>

## <a name="TerminalExitReason"></a><span class="code-item" id=3087>TerminalExitReason</span>

<div class="comment"><p>Terminal exit reason kind.</p>
</div>

#### Enumeration Members

<a name="TerminalExitReason.Unknown"></a><span class="ts" id=3088 data-target="#details-3088" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Unknown</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-3088">
<div class="comment"><p>Unknown reason.</p>
</div>
</div>

<a name="TerminalExitReason.Shutdown"></a><span class="ts" id=3089 data-target="#details-3089" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Shutdown</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-3089">
<div class="comment"><p>The window closed/reloaded.</p>
</div>
</div>

<a name="TerminalExitReason.Process"></a><span class="ts" id=3090 data-target="#details-3090" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Process</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-3090">
<div class="comment"><p>The shell process exited.</p>
</div>
</div>

<a name="TerminalExitReason.User"></a><span class="ts" id=3091 data-target="#details-3091" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">User</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-3091">
<div class="comment"><p>The user closed the terminal.</p>
</div>
</div>

<a name="TerminalExitReason.Extension"></a><span class="ts" id=3092 data-target="#details-3092" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Extension</span><span>: </span><span class="type-literal">4</span></span>
<div class="details collapse" id="details-3092">
<div class="comment"><p>An extension disposed the terminal.</p>
</div>
</div>
