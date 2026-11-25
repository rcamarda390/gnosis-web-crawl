---
title: "VS Code API: <a name=\"NotebookEditorSelectionChangeEvent\"></a><span class=\"code-item\" id=227>NotebookEditorSelectionChan"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookEditorSelectionChangeEvent\"></a><span class=\"code-item\" id=227>NotebookEditorSelectionChan."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-444.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-446.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookEditorSelectionChangeEvent"></a><span class="code-item" id=227>NotebookEditorSelectionChan.

## <a name="NotebookEditorSelectionChangeEvent"></a><span class="code-item" id=227>NotebookEditorSelectionChangeEvent</span>

<div class="comment"><p>Represents an event describing the change in a <a href="#NotebookEditor.selections">notebook editor&#39;s selections</a>.</p>
</div>

#### Properties

<a name="NotebookEditorSelectionChangeEvent.notebookEditor"></a><span class="ts" id=228 data-target="#details-228" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">notebookEditor</span><span>: </span><a class="type-ref" href="#NotebookEditor">NotebookEditor</a></span>
<div class="details collapse" id="details-228">
<div class="comment"><p>The <a href="#NotebookEditor">notebook editor</a> for which the selections have changed.</p>
</div>
</div>

<a name="NotebookEditorSelectionChangeEvent.selections"></a><span class="ts" id=229 data-target="#details-229" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selections</span><span>: </span>readonly <a class="type-ref" href="#NotebookRange">NotebookRange</a>[]</span>
<div class="details collapse" id="details-229">
<div class="comment"><p>The new value for the <a href="#NotebookEditor.selections">notebook editor&#39;s selections</a>.</p>
</div>
</div>

## <a name="NotebookEditorVisibleRangesChangeEvent"></a><span class="code-item" id=230>NotebookEditorVisibleRangesChangeEvent</span>

<div class="comment"><p>Represents an event describing the change in a <a href="#NotebookEditor.visibleRanges">notebook editor&#39;s visibleRanges</a>.</p>
</div>

#### Properties

<a name="NotebookEditorVisibleRangesChangeEvent.notebookEditor"></a><span class="ts" id=231 data-target="#details-231" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">notebookEditor</span><span>: </span><a class="type-ref" href="#NotebookEditor">NotebookEditor</a></span>
<div class="details collapse" id="details-231">
<div class="comment"><p>The <a href="#NotebookEditor">notebook editor</a> for which the visible ranges have changed.</p>
</div>
</div>

<a name="NotebookEditorVisibleRangesChangeEvent.visibleRanges"></a><span class="ts" id=232 data-target="#details-232" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">visibleRanges</span><span>: </span>readonly <a class="type-ref" href="#NotebookRange">NotebookRange</a>[]</span>
<div class="details collapse" id="details-232">
<div class="comment"><p>The new value for the <a href="#NotebookEditor.visibleRanges">notebook editor&#39;s visibleRanges</a>.</p>
</div>
</div>
