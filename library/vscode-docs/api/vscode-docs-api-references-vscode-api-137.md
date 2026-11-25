---
title: "VS Code API: <a name=\"BranchCoverage\"></a><span class=\"code-item\" id=4696>BranchCoverage</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"BranchCoverage\"></a><span class=\"code-item\" id=4696>BranchCoverage</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-136.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-138.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="BranchCoverage"></a><span class="code-item" id=4696>BranchCoverage</span> (cont. 2).

## <a name="BranchCoverage"></a><span class="code-item" id=4696>BranchCoverage</span> (cont. 2)

<a name="BranchCoverage.executed"></a><span class="ts" id=4702 data-target="#details-4702" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">executed</span><span>: </span><span class="type-intrinsic">number</span> &#124; <span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4702">
<div class="comment"><p>The number of times this branch was executed, or a boolean indicating
whether it was executed if the exact count is unknown. If zero or false,
the branch will be marked as un-covered.</p>
</div>
</div>

<a name="BranchCoverage.label"></a><span class="ts" id=4704 data-target="#details-4704" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4704">
<div class="comment"><p>Label for the branch, used in the context of &quot;the ${label} branch was
not taken,&quot; for example.</p>
</div>
</div>

<a name="BranchCoverage.location"></a><span class="ts" id=4703 data-target="#details-4703" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">location</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a> &#124; <a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-4703">
<div class="comment"><p>Branch location.</p>
</div>
</div>

## <a name="Breakpoint"></a><span class="code-item" id=4182>Breakpoint</span>

<div class="comment"><p>The base class of all breakpoint types.</p>
</div>

#### Constructors

## <a name="Breakpoint"></a><span class="code-item" id=4182>Breakpoint</span> (cont. 1)

<a name="Breakpoint.Breakpoint"></a><span class="ts" id=4184 data-target="#details-4184" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Breakpoint</span><span>(</span><span class="ident">enabled</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span>, <span class="ident">condition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">hitCondition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">logMessage</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#Breakpoint">Breakpoint</a></span>
<div class="details collapse" id="details-4184">
<div class="comment"><p>Creates a new breakpoint</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">enabled</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>Is breakpoint enabled.</p>
</div></td></tr>
<tr><td><span class="ident">condition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Expression for conditional breakpoints</p>
</div></td></tr>
<tr><td><span class="ident">hitCondition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Expression that controls how many hits of the breakpoint are ignored</p>
</div></td></tr>
<tr><td><span class="ident">logMessage</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Log message to display when breakpoint is hit</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Breakpoint">Breakpoint</a></td><td><div class="comment"></div></td></tr>
</table>
