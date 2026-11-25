---
title: "VS Code API: <a name=\"NotebookCellOutput\"></a><span class=\"code-item\" id=3849>NotebookCellOutput</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookCellOutput\"></a><span class=\"code-item\" id=3849>NotebookCellOutput</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-419.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-421.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookCellOutput"></a><span class="code-item" id=3849>NotebookCellOutput</span> (cont. 3).

## <a name="NotebookCellOutput"></a><span class="code-item" id=3849>NotebookCellOutput</span> (cont. 3)

<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">  vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">NotebookCellOutputItem</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">text</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'Hey'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'text/plain'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">) </span><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// INVALID: repeated type, editor will pick just one</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">]);</span></span>
<span class="line"></span></code></pre>
</div>
</div>

<a name="NotebookCellOutput.metadata"></a><span class="ts" id=3858 data-target="#details-3858" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">metadata</span><span>?</span><span>: </span></span>
<div class="details collapse" id="details-3858">
<div class="comment"><p>Arbitrary metadata for this cell output. Can be anything but must be JSON-stringifyable.</p>
</div>
</div>

## <a name="NotebookCellOutputItem"></a><span class="code-item" id=3825>NotebookCellOutputItem</span>

<div class="comment"><p>One representation of a <a href="#NotebookCellOutput">notebook output</a>, defined by MIME type and data.</p>
</div>

#### Static

<a name="NotebookCellOutputItem.error"></a><span class="ts" id=3841 data-target="#details-3841" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">error</span><span>(</span><span class="ident">value</span><span>: </span><span class="type-ref-ts">Error</span><span>)</span><span>: </span><a class="type-ref" href="#NotebookCellOutputItem">NotebookCellOutputItem</a></span>
<div class="details collapse" id="details-3841">
<div class="comment"><p>Factory function to create a <code>NotebookCellOutputItem</code> that uses
uses the <code>application/vnd.code.notebook.error</code> mime type.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">value</span><span>: </span><span class="type-ref-ts">Error</span></td><td><div class="comment"><p>An error object.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookCellOutputItem">NotebookCellOutputItem</a></td><td><div class="comment"><p>A new output item object.</p>
</div></td></tr>
</table>
</div>
</div>
