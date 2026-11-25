---
title: "VS Code API: <a name=\"Position\"></a><span class=\"code-item\" id=52>Position</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Position\"></a><span class=\"code-item\" id=52>Position</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-455.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-457.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Position"></a><span class="code-item" id=52>Position</span>.

## <a name="Position"></a><span class="code-item" id=52>Position</span>

<div class="comment"><p>Represents a line and character position, such as
the position of the cursor.</p>
<p>Position objects are <strong>immutable</strong>. Use the <a href="#Position.with">with</a> or
<a href="#Position.translate">translate</a> methods to derive new positions
from an existing position.</p>
</div>

#### Constructors

<a name="Position.Position"></a><span class="ts" id=54 data-target="#details-54" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Position</span><span>(</span><span class="ident">line</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">character</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-54">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">line</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>A zero-based line value.</p>
</div></td></tr>
<tr><td><span class="ident">character</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>A zero-based character value.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="Position"></a><span class="code-item" id=52>Position</span> (cont. 1)

<a name="Position.character"></a><span class="ts" id=58 data-target="#details-58" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">character</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-58">
<div class="comment"><p>The zero-based character value.</p>
<p>Character offsets are expressed using UTF-16 <a href="https://developer.mozilla.org/en-US/docs/Glossary/Code_unit">code units</a>.</p>
</div>
</div>

<a name="Position.line"></a><span class="ts" id=57 data-target="#details-57" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">line</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-57">
<div class="comment"><p>The zero-based line value.</p>
</div>
</div>

#### Methods

## <a name="Position"></a><span class="code-item" id=52>Position</span> (cont. 2)

<a name="Position.compareTo"></a><span class="ts" id=75 data-target="#details-75" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">compareTo</span><span>(</span><span class="ident">other</span><span>: </span><a class="type-ref" href="#Position">Position</a><span>)</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-75">
<div class="comment"><p>Compare this to <code>other</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">other</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">number</span></td><td><div class="comment"><p>A number smaller than zero if this position is before the given position,
a number greater than zero if this position is after the given position, or zero when
this and the given position are equal.</p>
</div></td></tr>
</table>
</div>
</div>
