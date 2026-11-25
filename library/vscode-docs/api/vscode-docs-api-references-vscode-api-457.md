---
title: "VS Code API: <a name=\"Position\"></a><span class=\"code-item\" id=52>Position</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Position\"></a><span class=\"code-item\" id=52>Position</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-456.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-458.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Position"></a><span class="code-item" id=52>Position</span> (cont. 3).

## <a name="Position"></a><span class="code-item" id=52>Position</span> (cont. 3)

<a name="Position.isAfter"></a><span class="ts" id=66 data-target="#details-66" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isAfter</span><span>(</span><span class="ident">other</span><span>: </span><a class="type-ref" href="#Position">Position</a><span>)</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-66">
<div class="comment"><p>Check if this position is after <code>other</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">other</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p><code>true</code> if position is on a greater line
or on the same line on a greater character.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="Position"></a><span class="code-item" id=52>Position</span> (cont. 4)

<a name="Position.isAfterOrEqual"></a><span class="ts" id=69 data-target="#details-69" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isAfterOrEqual</span><span>(</span><span class="ident">other</span><span>: </span><a class="type-ref" href="#Position">Position</a><span>)</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-69">
<div class="comment"><p>Check if this position is after or equal to <code>other</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">other</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p><code>true</code> if position is on a greater line
or on the same line on a greater or equal character.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="Position"></a><span class="code-item" id=52>Position</span> (cont. 5)

<a name="Position.isBefore"></a><span class="ts" id=60 data-target="#details-60" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isBefore</span><span>(</span><span class="ident">other</span><span>: </span><a class="type-ref" href="#Position">Position</a><span>)</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-60">
<div class="comment"><p>Check if this position is before <code>other</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">other</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p><code>true</code> if position is on a smaller line
or on the same line on a smaller character.</p>
</div></td></tr>
</table>
</div>
</div>
