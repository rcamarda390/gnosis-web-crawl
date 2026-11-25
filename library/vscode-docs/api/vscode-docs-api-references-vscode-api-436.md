---
title: "VS Code API: <a name=\"NotebookDocumentContentOptions\"></a><span class=\"code-item\" id=3895>NotebookDocumentContentOptions"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookDocumentContentOptions\"></a><span class=\"code-item\" id=3895>NotebookDocumentContentOptions."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-435.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-437.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookDocumentContentOptions"></a><span class="code-item" id=3895>NotebookDocumentContentOptions.

## <a name="NotebookDocumentContentOptions"></a><span class="code-item" id=3895>NotebookDocumentContentOptions</span>

<div class="comment"><p>Notebook content options define what parts of a notebook are persisted. Note</p>
<p>For instance, a notebook serializer can opt-out of saving outputs and in that case the editor doesn&#39;t mark a
notebooks as <a href="#NotebookDocument.isDirty">dirty</a> when its output has changed.</p>
</div>

#### Properties

<a name="NotebookDocumentContentOptions.transientCellMetadata"></a><span class="ts" id=3897 data-target="#details-3897" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">transientCellMetadata</span><span>?</span><span>: </span></span>
<div class="details collapse" id="details-3897">
<div class="comment"><p>Controls if a cell metadata property change event will trigger notebook document content
change events and if it will be used in the diff editor, defaults to false. If the
content provider doesn&#39;t persist a metadata property in the file document, it should be
set to true.</p>
</div>
</div>

<a name="NotebookDocumentContentOptions.transientDocumentMetadata"></a><span class="ts" id=3901 data-target="#details-3901" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">transientDocumentMetadata</span><span>?</span><span>: </span></span>
<div class="details collapse" id="details-3901">
<div class="comment"><p>Controls if a document metadata property change event will trigger notebook document
content change event and if it will be used in the diff editor, defaults to false. If the
content provider doesn&#39;t persist a metadata property in the file document, it should be
set to true.</p>
</div>
</div>

## <a name="NotebookDocumentContentOptions"></a><span class="code-item" id=3895>NotebookDocumentContentOptions</span> (cont. 1)

<a name="NotebookDocumentContentOptions.transientOutputs"></a><span class="ts" id=3896 data-target="#details-3896" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">transientOutputs</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3896">
<div class="comment"><p>Controls if output change events will trigger notebook document content change events and
if it will be used in the diff editor, defaults to false. If the content provider doesn&#39;t
persist the outputs in the file document, this should be set to true.</p>
</div>
</div>
