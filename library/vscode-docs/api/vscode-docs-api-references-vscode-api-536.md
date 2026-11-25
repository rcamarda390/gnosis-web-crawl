---
title: "VS Code API: <a name=\"StatementCoverage\"></a><span class=\"code-item\" id=4687>StatementCoverage</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"StatementCoverage\"></a><span class=\"code-item\" id=4687>StatementCoverage</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-535.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-537.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="StatementCoverage"></a><span class="code-item" id=4687>StatementCoverage</span> (cont. 1).

## <a name="StatementCoverage"></a><span class="code-item" id=4687>StatementCoverage</span> (cont. 1)

<a name="StatementCoverage.StatementCoverage"></a><span class="ts" id=4689 data-target="#details-4689" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">StatementCoverage</span><span>(</span><span class="ident">executed</span><span>: </span><span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span>, <span class="ident">location</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Position">Position</a>, <span class="ident">branches</span><span>?</span><span>: </span><a class="type-ref" href="#BranchCoverage">BranchCoverage</a>[]<span>)</span><span>: </span><a class="type-ref" href="#StatementCoverage">StatementCoverage</a></span>
<div class="details collapse" id="details-4689">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">executed</span><span>: </span><span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>The number of times this statement was executed, or a
boolean indicating  whether it was executed if the exact count is
unknown. If zero or false, the statement will be marked as un-covered.</p>
</div></td></tr>
<tr><td><span class="ident">location</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The statement position.</p>
</div></td></tr>
<tr><td><span class="ident">branches</span><span>?</span><span>: </span><a class="type-ref" href="#BranchCoverage">BranchCoverage</a>[]</td><td><div class="comment"><p>Coverage from branches of this line.  If it&#39;s not a
conditional, this should be omitted.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="StatementCoverage"></a><span class="code-item" id=4687>StatementCoverage</span> (cont. 2)

<tr><td><a class="type-ref" href="#StatementCoverage">StatementCoverage</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="StatementCoverage.branches"></a><span class="ts" id=4695 data-target="#details-4695" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">branches</span><span>: </span><a class="type-ref" href="#BranchCoverage">BranchCoverage</a>[]</span>
<div class="details collapse" id="details-4695">
<div class="comment"><p>Coverage from branches of this line or statement. If it&#39;s not a
conditional, this will be empty.</p>
</div>
</div>

<a name="StatementCoverage.executed"></a><span class="ts" id=4693 data-target="#details-4693" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">executed</span><span>: </span><span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4693">
<div class="comment"><p>The number of times this statement was executed, or a boolean indicating
whether it was executed if the exact count is unknown. If zero or false,
the statement will be marked as un-covered.</p>
</div>
</div>

<a name="StatementCoverage.location"></a><span class="ts" id=4694 data-target="#details-4694" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">location</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-4694">
<div class="comment"><p>Statement location.</p>
</div>
</div>
