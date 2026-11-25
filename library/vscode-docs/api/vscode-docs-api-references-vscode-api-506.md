---
title: "VS Code API: <a name=\"Selection\"></a><span class=\"code-item\" id=130>Selection</span> (cont. 7)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Selection\"></a><span class=\"code-item\" id=130>Selection</span> (cont. 7)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-505.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-507.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Selection"></a><span class="code-item" id=130>Selection</span> (cont. 7).

## <a name="Selection"></a><span class="code-item" id=130>Selection</span> (cont. 7)

<a name="Selection.union"></a><span class="ts" id=157 data-target="#details-157" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">union</span><span>(</span><span class="ident">other</span><span>: </span><a class="type-ref" href="#Range">Range</a><span>)</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-157">
<div class="comment"><p>Compute the union of <code>other</code> with this range.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">other</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>A range.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>A range of smaller start position and the greater end position.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="Selection"></a><span class="code-item" id=130>Selection</span> (cont. 8)

<a name="Selection.with"></a><span class="ts" id=160 data-target="#details-160" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">with</span><span>(</span><span class="ident">start</span><span>?</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">end</span><span>?</span><span>: </span><a class="type-ref" href="#Position">Position</a><span>)</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-160">
<div class="comment"><p>Derived a new range from this range.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">start</span><span>?</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position that should be used as start. The default value is the <a href="#Range.start">current start</a>.</p>
</div></td></tr>
<tr><td><span class="ident">end</span><span>?</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position that should be used as end. The default value is the <a href="#Range.end">current end</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>A range derived from this range with the given start and end position.
If start and end are not different <code>this</code> range will be returned.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="Selection"></a><span class="code-item" id=130>Selection</span> (cont. 9)

<a name="Selection.with"></a><span class="ts" id=163 data-target="#details-163" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">with</span><span>(</span><span class="ident">change</span><span>: </span>{end: <a class="type-ref" href="#Position">Position</a>, start: <a class="type-ref" href="#Position">Position</a>}<span>)</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-163">
<div class="comment"><p>Derived a new range from this range.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">change</span><span>: </span>{end: <a class="type-ref" href="#Position">Position</a>, start: <a class="type-ref" href="#Position">Position</a>}</td><td><div class="comment"><p>An object that describes a change to this range.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>A range that reflects the given change. Will return <code>this</code> range if the change
is not changing anything.</p>
</div></td></tr>
</table>
</div>
</div>
