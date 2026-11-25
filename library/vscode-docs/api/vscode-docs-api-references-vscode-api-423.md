---
title: "VS Code API: <a name=\"NotebookCellOutputItem\"></a><span class=\"code-item\" id=3825>NotebookCellOutputItem</span> (cont. 5"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookCellOutputItem\"></a><span class=\"code-item\" id=3825>NotebookCellOutputItem</span> (cont. 5."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-422.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-424.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookCellOutputItem"></a><span class="code-item" id=3825>NotebookCellOutputItem</span> (cont. 5.

## <a name="NotebookCellOutputItem"></a><span class="code-item" id=3825>NotebookCellOutputItem</span> (cont. 5)

<a name="NotebookCellOutputItem.NotebookCellOutputItem"></a><span class="ts" id=3844 data-target="#details-3844" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">NotebookCellOutputItem</span><span>(</span><span class="ident">data</span><span>: </span><span class="type-ref-ts">Uint8Array</span>, <span class="ident">mime</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#NotebookCellOutputItem">NotebookCellOutputItem</a></span>
<div class="details collapse" id="details-3844">
<div class="comment"><p>Create a new notebook cell output item.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">data</span><span>: </span><span class="type-ref-ts">Uint8Array</span></td><td><div class="comment"><p>The value of the output item.</p>
</div></td></tr>
<tr><td><span class="ident">mime</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The mime type of the output item.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookCellOutputItem">NotebookCellOutputItem</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="NotebookCellOutputItem.data"></a><span class="ts" id=3848 data-target="#details-3848" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">data</span><span>: </span><span class="type-ref-ts">Uint8Array</span></span>
<div class="details collapse" id="details-3848">
<div class="comment"><p>The data of this output item. Must always be an array of unsigned 8-bit integers.</p>
</div>
</div>

## <a name="NotebookCellOutputItem"></a><span class="code-item" id=3825>NotebookCellOutputItem</span> (cont. 6)

<a name="NotebookCellOutputItem.mime"></a><span class="ts" id=3847 data-target="#details-3847" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">mime</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3847">
<div class="comment"><p>The mime type which determines how the <a href="#NotebookCellOutputItem.data">data</a>-property
is interpreted.</p>
<p>Notebooks have built-in support for certain mime-types, extensions can add support for new
types and override existing types.</p>
</div>
</div>

## <a name="NotebookCellStatusBarAlignment"></a><span class="code-item" id=3969>NotebookCellStatusBarAlignment</span>

<div class="comment"><p>Represents the alignment of status bar items.</p>
</div>

#### Enumeration Members

<a name="NotebookCellStatusBarAlignment.Left"></a><span class="ts" id=3970 data-target="#details-3970" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Left</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-3970">
<div class="comment"><p>Aligned to the left side.</p>
</div>
</div>

<a name="NotebookCellStatusBarAlignment.Right"></a><span class="ts" id=3971 data-target="#details-3971" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Right</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-3971">
<div class="comment"><p>Aligned to the right side.</p>
</div>
</div>
