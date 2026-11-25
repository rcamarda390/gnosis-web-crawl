---
title: "VS Code API: <a name=\"TextEditor\"></a><span class=\"code-item\" id=334>TextEditor</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextEditor\"></a><span class=\"code-item\" id=334>TextEditor</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-637.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-639.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextEditor"></a><span class="code-item" id=334>TextEditor</span>.

## <a name="TextEditor"></a><span class="code-item" id=334>TextEditor</span>

<div class="comment"><p>Represents an editor that is attached to a <a href="#TextDocument">document</a>.</p>
</div>

#### Properties

<a name="TextEditor.document"></a><span class="ts" id=335 data-target="#details-335" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></span>
<div class="details collapse" id="details-335">
<div class="comment"><p>The document associated with this text editor. The document will be the same for the entire lifetime of this text editor.</p>
</div>
</div>

<a name="TextEditor.options"></a><span class="ts" id=339 data-target="#details-339" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">options</span><span>: </span><a class="type-ref" href="#TextEditorOptions">TextEditorOptions</a></span>
<div class="details collapse" id="details-339">
<div class="comment"><p>Text editor options.</p>
</div>
</div>

<a name="TextEditor.selection"></a><span class="ts" id=336 data-target="#details-336" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selection</span><span>: </span><a class="type-ref" href="#Selection">Selection</a></span>
<div class="details collapse" id="details-336">
<div class="comment"><p>The primary selection on this text editor. Shorthand for <code>TextEditor.selections[0]</code>.</p>
</div>
</div>

<a name="TextEditor.selections"></a><span class="ts" id=337 data-target="#details-337" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selections</span><span>: </span>readonly <a class="type-ref" href="#Selection">Selection</a>[]</span>
<div class="details collapse" id="details-337">
<div class="comment"><p>The selections in this text editor. The primary selection is always at index 0.</p>
</div>
</div>

## <a name="TextEditor"></a><span class="code-item" id=334>TextEditor</span> (cont. 1)

<a name="TextEditor.viewColumn"></a><span class="ts" id=340 data-target="#details-340" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">viewColumn</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a></span>
<div class="details collapse" id="details-340">
<div class="comment"><p>The column in which this editor shows. Will be <code>undefined</code> in case this
isn&#39;t one of the main editors, e.g. an embedded editor, or when the editor
column is larger than three.</p>
</div>
</div>

<a name="TextEditor.visibleRanges"></a><span class="ts" id=338 data-target="#details-338" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">visibleRanges</span><span>: </span>readonly <a class="type-ref" href="#Range">Range</a>[]</span>
<div class="details collapse" id="details-338">
<div class="comment"><p>The current visible ranges in the editor (vertically).
This accounts only for vertical scrolling, and not for horizontal scrolling.</p>
</div>
</div>

#### Methods
