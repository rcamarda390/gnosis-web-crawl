---
title: "VS Code API: <a name=\"Position\"></a><span class=\"code-item\" id=52>Position</span> (cont. 9)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Position\"></a><span class=\"code-item\" id=52>Position</span> (cont. 9)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-458.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-460.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Position"></a><span class="code-item" id=52>Position</span> (cont. 9).

## <a name="Position"></a><span class="code-item" id=52>Position</span> (cont. 9)

<a name="Position.translate"></a><span class="ts" id=81 data-target="#details-81" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">translate</span><span>(</span><span class="ident">change</span><span>: </span>{characterDelta: <span class="type-intrinsic">number</span>, lineDelta: <span class="type-intrinsic">number</span>}<span>)</span><span>: </span><a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-81">
<div class="comment"><p>Derived a new position relative to this position.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">change</span><span>: </span>{characterDelta: <span class="type-intrinsic">number</span>, lineDelta: <span class="type-intrinsic">number</span>}</td><td><div class="comment"><p>An object that describes a delta to this position.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position that reflects the given delta. Will return <code>this</code> position if the change
is not changing anything.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="Position"></a><span class="code-item" id=52>Position</span> (cont. 10)

<a name="Position.with"></a><span class="ts" id=87 data-target="#details-87" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">with</span><span>(</span><span class="ident">line</span><span>?</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">character</span><span>?</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-87">
<div class="comment"><p>Create a new position derived from this position.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">line</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>Value that should be used as line value, default is the <a href="#Position.line">existing value</a></p>
</div></td></tr>
<tr><td><span class="ident">character</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>Value that should be used as character value, default is the <a href="#Position.character">existing value</a></p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position where line and character are replaced by the given values.</p>
</div></td></tr>
</table>
</div>
</div>
