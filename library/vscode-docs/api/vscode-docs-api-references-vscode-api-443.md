---
title: "VS Code API: <a name=\"NotebookEditor\"></a><span class=\"code-item\" id=3721>NotebookEditor</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookEditor\"></a><span class=\"code-item\" id=3721>NotebookEditor</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-442.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-444.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookEditor"></a><span class="code-item" id=3721>NotebookEditor</span>.

## <a name="NotebookEditor"></a><span class="code-item" id=3721>NotebookEditor</span>

<div class="comment"><p>Represents a notebook editor that is attached to a <a href="#NotebookDocument">notebook</a>.
Additional properties of the NotebookEditor are available in the proposed
API, which will be finalized later.</p>
</div>

#### Properties

<a name="NotebookEditor.notebook"></a><span class="ts" id=3722 data-target="#details-3722" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">notebook</span><span>: </span><a class="type-ref" href="#NotebookDocument">NotebookDocument</a></span>
<div class="details collapse" id="details-3722">
<div class="comment"><p>The <a href="#NotebookDocument">notebook document</a> associated with this notebook editor.</p>
</div>
</div>

<a name="NotebookEditor.selection"></a><span class="ts" id=3723 data-target="#details-3723" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selection</span><span>: </span><a class="type-ref" href="#NotebookRange">NotebookRange</a></span>
<div class="details collapse" id="details-3723">
<div class="comment"><p>The primary selection in this notebook editor.</p>
</div>
</div>

<a name="NotebookEditor.selections"></a><span class="ts" id=3724 data-target="#details-3724" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selections</span><span>: </span>readonly <a class="type-ref" href="#NotebookRange">NotebookRange</a>[]</span>
<div class="details collapse" id="details-3724">
<div class="comment"><p>All selections in this notebook editor.</p>
<p>The primary selection (or focused range) is <code>selections[0]</code>. When the document has no cells, the primary selection is empty <code>{ start: 0, end: 0 }</code>;</p>
</div>
</div>

## <a name="NotebookEditor"></a><span class="code-item" id=3721>NotebookEditor</span> (cont. 1)

<a name="NotebookEditor.viewColumn"></a><span class="ts" id=3726 data-target="#details-3726" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">viewColumn</span><span>?</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a></span>
<div class="details collapse" id="details-3726">
<div class="comment"><p>The column in which this editor shows.</p>
</div>
</div>

<a name="NotebookEditor.visibleRanges"></a><span class="ts" id=3725 data-target="#details-3725" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">visibleRanges</span><span>: </span>readonly <a class="type-ref" href="#NotebookRange">NotebookRange</a>[]</span>
<div class="details collapse" id="details-3725">
<div class="comment"><p>The current visible ranges in the editor (vertically).</p>
</div>
</div>

#### Methods
