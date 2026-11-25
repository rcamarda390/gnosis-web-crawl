---
title: "VS Code API: <a name=\"NotebookDocumentShowOptions\"></a><span class=\"code-item\" id=233>NotebookDocumentShowOptions</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookDocumentShowOptions\"></a><span class=\"code-item\" id=233>NotebookDocumentShowOptions</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-436.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-438.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookDocumentShowOptions"></a><span class="code-item" id=233>NotebookDocumentShowOptions</span>.

## <a name="NotebookDocumentShowOptions"></a><span class="code-item" id=233>NotebookDocumentShowOptions</span>

<div class="comment"><p>Represents options to configure the behavior of showing a <a href="#NotebookDocument">notebook document</a> in an <a href="#NotebookEditor">notebook editor</a>.</p>
</div>

#### Properties

<a name="NotebookDocumentShowOptions.preserveFocus"></a><span class="ts" id=235 data-target="#details-235" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-235">
<div class="comment"><p>An optional flag that when <code>true</code> will stop the <a href="#NotebookEditor">notebook editor</a> from taking focus.</p>
</div>
</div>

<a name="NotebookDocumentShowOptions.preview"></a><span class="ts" id=236 data-target="#details-236" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">preview</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-236">
<div class="comment"><p>An optional flag that controls if an <a href="#NotebookEditor">notebook editor</a>-tab shows as preview. Preview tabs will
be replaced and reused until set to stay - either explicitly or through editing. The default behaviour depends
on the <code>workbench.editor.enablePreview</code>-setting.</p>
</div>
</div>

<a name="NotebookDocumentShowOptions.selections"></a><span class="ts" id=237 data-target="#details-237" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selections</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#NotebookRange">NotebookRange</a>[]</span>
<div class="details collapse" id="details-237">
<div class="comment"><p>An optional selection to apply for the document in the <a href="#NotebookEditor">notebook editor</a>.</p>
</div>
</div>

## <a name="NotebookDocumentShowOptions"></a><span class="code-item" id=233>NotebookDocumentShowOptions</span> (cont. 1)

<a name="NotebookDocumentShowOptions.viewColumn"></a><span class="ts" id=234 data-target="#details-234" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">viewColumn</span><span>?</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a></span>
<div class="details collapse" id="details-234">
<div class="comment"><p>An optional view column in which the <a href="#NotebookEditor">notebook editor</a> should be shown.
The default is the <a href="#ViewColumn.Active">active</a>. Columns that do not exist
will be created as needed up to the maximum of <a href="#ViewColumn.Nine">ViewColumn.Nine</a>.
Use <a href="#ViewColumn.Beside">ViewColumn.Beside</a> to open the editor to the side of the currently
active one.</p>
</div>
</div>
