---
title: "VS Code API: <a name=\"FunctionBreakpoint\"></a><span class=\"code-item\" id=4208>FunctionBreakpoint</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FunctionBreakpoint\"></a><span class=\"code-item\" id=4208>FunctionBreakpoint</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-328.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-330.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FunctionBreakpoint"></a><span class="code-item" id=4208>FunctionBreakpoint</span> (cont. 1).

## <a name="FunctionBreakpoint"></a><span class="code-item" id=4208>FunctionBreakpoint</span> (cont. 1)

<a name="FunctionBreakpoint.FunctionBreakpoint"></a><span class="ts" id=4210 data-target="#details-4210" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">FunctionBreakpoint</span><span>(</span><span class="ident">functionName</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">enabled</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span>, <span class="ident">condition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">hitCondition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">logMessage</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#FunctionBreakpoint">FunctionBreakpoint</a></span>
<div class="details collapse" id="details-4210">
<div class="comment"><p>Create a new function breakpoint.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">functionName</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">enabled</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">condition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">hitCondition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">logMessage</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="FunctionBreakpoint"></a><span class="code-item" id=4208>FunctionBreakpoint</span> (cont. 2)

<tr><td><a class="type-ref" href="#FunctionBreakpoint">FunctionBreakpoint</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="FunctionBreakpoint.condition"></a><span class="ts" id=4219 data-target="#details-4219" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">condition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4219">
<div class="comment"><p>An optional expression for conditional breakpoints.</p>
</div>
</div>

<a name="FunctionBreakpoint.enabled"></a><span class="ts" id=4218 data-target="#details-4218" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">enabled</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4218">
<div class="comment"><p>Is breakpoint enabled.</p>
</div>
</div>

<a name="FunctionBreakpoint.functionName"></a><span class="ts" id=4216 data-target="#details-4216" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">functionName</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4216">
<div class="comment"><p>The name of the function to which this breakpoint is attached.</p>
</div>
</div>

<a name="FunctionBreakpoint.hitCondition"></a><span class="ts" id=4220 data-target="#details-4220" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">hitCondition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4220">
<div class="comment"><p>An optional expression that controls how many hits of the breakpoint are ignored.</p>
</div>
</div>
