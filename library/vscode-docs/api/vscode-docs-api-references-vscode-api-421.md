---
title: "VS Code API: <a name=\"NotebookCellOutputItem\"></a><span class=\"code-item\" id=3825>NotebookCellOutputItem</span> (cont. 1"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookCellOutputItem\"></a><span class=\"code-item\" id=3825>NotebookCellOutputItem</span> (cont. 1."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-420.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-422.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookCellOutputItem"></a><span class="code-item" id=3825>NotebookCellOutputItem</span> (cont. 1.

## <a name="NotebookCellOutputItem"></a><span class="code-item" id=3825>NotebookCellOutputItem</span> (cont. 1)

<a name="NotebookCellOutputItem.json"></a><span class="ts" id=3831 data-target="#details-3831" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">json</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">any</span>, <span class="ident">mime</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#NotebookCellOutputItem">NotebookCellOutputItem</a></span>
<div class="details collapse" id="details-3831">
<div class="comment"><p>Factory function to create a <code>NotebookCellOutputItem</code> from
a JSON object.</p>
<p><em>Note</em> that this function is not expecting &quot;stringified JSON&quot; but
an object that can be stringified. This function will throw an error
when the passed value cannot be JSON-stringified.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">any</span></td><td><div class="comment"><p>A JSON-stringifyable value.</p>
</div></td></tr>
<tr><td><span class="ident">mime</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Optional MIME type, defaults to <code>application/json</code></p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookCellOutputItem">NotebookCellOutputItem</a></td><td><div class="comment"><p>A new output item object.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="NotebookCellOutputItem"></a><span class="code-item" id=3825>NotebookCellOutputItem</span> (cont. 2)

<a name="NotebookCellOutputItem.stderr"></a><span class="ts" id=3838 data-target="#details-3838" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">stderr</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#NotebookCellOutputItem">NotebookCellOutputItem</a></span>
<div class="details collapse" id="details-3838">
<div class="comment"><p>Factory function to create a <code>NotebookCellOutputItem</code> that uses
uses the <code>application/vnd.code.notebook.stderr</code> mime type.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A string.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookCellOutputItem">NotebookCellOutputItem</a></td><td><div class="comment"><p>A new output item object.</p>
</div></td></tr>
</table>
</div>
</div>
