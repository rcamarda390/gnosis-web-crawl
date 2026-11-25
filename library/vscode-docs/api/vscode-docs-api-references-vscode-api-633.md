---
title: "VS Code API: <a name=\"TextDocumentShowOptions\"></a><span class=\"code-item\" id=222>TextDocumentShowOptions</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextDocumentShowOptions\"></a><span class=\"code-item\" id=222>TextDocumentShowOptions</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-632.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-634.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextDocumentShowOptions"></a><span class="code-item" id=222>TextDocumentShowOptions</span>.

## <a name="TextDocumentShowOptions"></a><span class="code-item" id=222>TextDocumentShowOptions</span>

<div class="comment"><p>Represents options to configure the behavior of showing a <a href="#TextDocument">document</a> in an <a href="#TextEditor">editor</a>.</p>
</div>

#### Properties

<a name="TextDocumentShowOptions.preserveFocus"></a><span class="ts" id=224 data-target="#details-224" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-224">
<div class="comment"><p>An optional flag that when <code>true</code> will stop the <a href="#TextEditor">editor</a> from taking focus.</p>
</div>
</div>

<a name="TextDocumentShowOptions.preview"></a><span class="ts" id=225 data-target="#details-225" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">preview</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-225">
<div class="comment"><p>An optional flag that controls if an <a href="#TextEditor">editor</a>-tab shows as preview. Preview tabs will
be replaced and reused until set to stay - either explicitly or through editing.</p>
<p><em>Note</em> that the flag is ignored if a user has disabled preview editors in settings.</p>
</div>
</div>

<a name="TextDocumentShowOptions.selection"></a><span class="ts" id=226 data-target="#details-226" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selection</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-226">
<div class="comment"><p>An optional selection to apply for the document in the <a href="#TextEditor">editor</a>.</p>
</div>
</div>

## <a name="TextDocumentShowOptions"></a><span class="code-item" id=222>TextDocumentShowOptions</span> (cont. 1)

<a name="TextDocumentShowOptions.viewColumn"></a><span class="ts" id=223 data-target="#details-223" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">viewColumn</span><span>?</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a></span>
<div class="details collapse" id="details-223">
<div class="comment"><p>An optional view column in which the <a href="#TextEditor">editor</a> should be shown.
The default is the <a href="#ViewColumn.Active">active</a>. Columns that do not exist
will be created as needed up to the maximum of <a href="#ViewColumn.Nine">ViewColumn.Nine</a>.
Use <a href="#ViewColumn.Beside">ViewColumn.Beside</a> to open the editor to the side of the currently
active one.</p>
</div>
</div>

## <a name="TextDocumentWillSaveEvent"></a><span class="code-item" id=3294>TextDocumentWillSaveEvent</span>

<div class="comment"><p>An event that is fired when a <a href="#TextDocument">document</a> will be saved.</p>
<p>To make modifications to the document before it is being saved, call the
<a href="#TextDocumentWillSaveEvent.waitUntil">waitUntil</a>-function with a thenable
that resolves to an array of <a href="#TextEdit">text edits</a>.</p>
</div>

#### Properties

<a name="TextDocumentWillSaveEvent.document"></a><span class="ts" id=3295 data-target="#details-3295" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></span>
<div class="details collapse" id="details-3295">
<div class="comment"><p>The document that will be saved.</p>
</div>
</div>

<a name="TextDocumentWillSaveEvent.reason"></a><span class="ts" id=3296 data-target="#details-3296" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">reason</span><span>: </span><a class="type-ref" href="#TextDocumentSaveReason">TextDocumentSaveReason</a></span>
<div class="details collapse" id="details-3296">
<div class="comment"><p>The reason why save was triggered.</p>
</div>
</div>

#### Methods
