---
title: "VS Code API: <a name=\"Position\"></a><span class=\"code-item\" id=52>Position</span> (cont. 6)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Position\"></a><span class=\"code-item\" id=52>Position</span> (cont. 6)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-457.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-459.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Position"></a><span class="code-item" id=52>Position</span> (cont. 6).

## <a name="Position"></a><span class="code-item" id=52>Position</span> (cont. 6)

<a name="Position.isBeforeOrEqual"></a><span class="ts" id=63 data-target="#details-63" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isBeforeOrEqual</span><span>(</span><span class="ident">other</span><span>: </span><a class="type-ref" href="#Position">Position</a><span>)</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-63">
<div class="comment"><p>Check if this position is before or equal to <code>other</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">other</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p><code>true</code> if position is on a smaller line
or on the same line on a smaller or equal character.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="Position"></a><span class="code-item" id=52>Position</span> (cont. 7)

<a name="Position.isEqual"></a><span class="ts" id=72 data-target="#details-72" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isEqual</span><span>(</span><span class="ident">other</span><span>: </span><a class="type-ref" href="#Position">Position</a><span>)</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-72">
<div class="comment"><p>Check if this position is equal to <code>other</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">other</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p><code>true</code> if the line and character of the given position are equal to
the line and character of this position.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="Position"></a><span class="code-item" id=52>Position</span> (cont. 8)

<a name="Position.translate"></a><span class="ts" id=78 data-target="#details-78" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">translate</span><span>(</span><span class="ident">lineDelta</span><span>?</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">characterDelta</span><span>?</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-78">
<div class="comment"><p>Create a new position relative to this position.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">lineDelta</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>Delta value for the line value, default is <code>0</code>.</p>
</div></td></tr>
<tr><td><span class="ident">characterDelta</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>Delta value for the character value, default is <code>0</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position which line and character is the sum of the current line and
character and the corresponding deltas.</p>
</div></td></tr>
</table>
</div>
</div>
