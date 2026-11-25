---
title: "VS Code API: <a name=\"NotebookCellData\"></a><span class=\"code-item\" id=3862>NotebookCellData</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookCellData\"></a><span class=\"code-item\" id=3862>NotebookCellData</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-411.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-413.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookCellData"></a><span class="code-item" id=3862>NotebookCellData</span> (cont. 1).

## <a name="NotebookCellData"></a><span class="code-item" id=3862>NotebookCellData</span> (cont. 1)

<a name="NotebookCellData.executionSummary"></a><span class="ts" id=3876 data-target="#details-3876" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">executionSummary</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookCellExecutionSummary">NotebookCellExecutionSummary</a></span>
<div class="details collapse" id="details-3876">
<div class="comment"><p>The execution summary of this cell data.</p>
</div>
</div>

<a name="NotebookCellData.kind"></a><span class="ts" id=3868 data-target="#details-3868" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>: </span><a class="type-ref" href="#NotebookCellKind">NotebookCellKind</a></span>
<div class="details collapse" id="details-3868">
<div class="comment"><p>The <a href="#NotebookCellKind">kind</a> of this cell data.</p>
</div>
</div>

<a name="NotebookCellData.languageId"></a><span class="ts" id=3870 data-target="#details-3870" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">languageId</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3870">
<div class="comment"><p>The language identifier of the source value of this cell data. Any value from
<a href="#languages.getLanguages">getLanguages</a> is possible.</p>
</div>
</div>

<a name="NotebookCellData.metadata"></a><span class="ts" id=3872 data-target="#details-3872" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">metadata</span><span>?</span><span>: </span></span>
<div class="details collapse" id="details-3872">
<div class="comment"><p>Arbitrary metadata of this cell data. Can be anything but must be JSON-stringifyable.</p>
</div>
</div>

## <a name="NotebookCellData"></a><span class="code-item" id=3862>NotebookCellData</span> (cont. 2)

<a name="NotebookCellData.outputs"></a><span class="ts" id=3871 data-target="#details-3871" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">outputs</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookCellOutput">NotebookCellOutput</a>[]</span>
<div class="details collapse" id="details-3871">
<div class="comment"><p>The outputs of this cell data.</p>
</div>
</div>

<a name="NotebookCellData.value"></a><span class="ts" id=3869 data-target="#details-3869" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3869">
<div class="comment"><p>The source value of this cell data - either source code or formatted text.</p>
</div>
</div>
