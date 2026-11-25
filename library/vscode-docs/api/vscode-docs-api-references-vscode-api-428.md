---
title: "VS Code API: <a name=\"NotebookController\"></a><span class=\"code-item\" id=3908>NotebookController</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookController\"></a><span class=\"code-item\" id=3908>NotebookController</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-427.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-429.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span> (cont. 5).

## <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span> (cont. 5)

<a name="NotebookController.interruptHandler"></a><span class="ts" id=3925 data-target="#details-3925" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">interruptHandler</span><span>?</span><span>: </span>(notebook: <a class="type-ref" href="#NotebookDocument">NotebookDocument</a>) =&gt; <span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-3925">
<div class="comment"><p>Optional interrupt handler.</p>
<p>By default cell execution is canceled via <a href="#NotebookCellExecution.token">tokens</a>. Cancellation
tokens require that a controller can keep track of its execution so that it can cancel a specific execution at a later
point. Not all scenarios allow for that, eg. REPL-style controllers often work by interrupting whatever is currently
running. For those cases the interrupt handler exists - it can be thought of as the equivalent of <code>SIGINT</code>
or <code>Control+C</code> in terminals.</p>
<p><em>Note</em> that supporting <a href="#NotebookCellExecution.token">cancellation tokens</a> is preferred and that interrupt handlers should
only be used when tokens cannot be supported.</p>
</div>
<div class="comment"></div>
<div class="signature variable-declaration-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">notebook</span><span>: </span><a class="type-ref" href="#NotebookDocument">NotebookDocument</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="NotebookController"></a><span class="code-item" id=3908>NotebookController</span> (cont. 6)

<a name="NotebookController.label"></a><span class="ts" id=3912 data-target="#details-3912" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3912">
<div class="comment"><p>The human-readable label of this notebook controller.</p>
</div>
</div>

<a name="NotebookController.notebookType"></a><span class="ts" id=3910 data-target="#details-3910" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3910">
<div class="comment"><p>The notebook type this controller is for.</p>
</div>
</div>
