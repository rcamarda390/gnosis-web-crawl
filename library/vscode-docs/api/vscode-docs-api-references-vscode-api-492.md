---
title: "VS Code API: <a name=\"Range\"></a><span class=\"code-item\" id=95>Range</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Range\"></a><span class=\"code-item\" id=95>Range</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-491.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-493.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Range"></a><span class="code-item" id=95>Range</span> (cont. 1).

## <a name="Range"></a><span class="code-item" id=95>Range</span> (cont. 1)

<a name="Range.Range"></a><span class="ts" id=100 data-target="#details-100" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Range</span><span>(</span><span class="ident">startLine</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">startCharacter</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">endLine</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">endCharacter</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-100">
<div class="comment"><p>Create a new range from number coordinates. It is a shorter equivalent of
using <code>new Range(new Position(startLine, startCharacter), new Position(endLine, endCharacter))</code></p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">startLine</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>A zero-based line value.</p>
</div></td></tr>
<tr><td><span class="ident">startCharacter</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>A zero-based character value.</p>
</div></td></tr>
<tr><td><span class="ident">endLine</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>A zero-based line value.</p>
</div></td></tr>
<tr><td><span class="ident">endCharacter</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>A zero-based character value.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="Range"></a><span class="code-item" id=95>Range</span> (cont. 2)

<a name="Range.end"></a><span class="ts" id=106 data-target="#details-106" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">end</span><span>: </span><a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-106">
<div class="comment"><p>The end position. It is after or equal to <a href="#Range.start">start</a>.</p>
</div>
</div>

<a name="Range.isEmpty"></a><span class="ts" id=107 data-target="#details-107" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isEmpty</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-107">
<div class="comment"><p><code>true</code> if <code>start</code> and <code>end</code> are equal.</p>
</div>
</div>

<a name="Range.isSingleLine"></a><span class="ts" id=108 data-target="#details-108" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isSingleLine</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-108">
<div class="comment"><p><code>true</code> if <code>start.line</code> and <code>end.line</code> are equal.</p>
</div>
</div>

<a name="Range.start"></a><span class="ts" id=105 data-target="#details-105" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">start</span><span>: </span><a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-105">
<div class="comment"><p>The start position. It is before or equal to <a href="#Range.end">end</a>.</p>
</div>
</div>

#### Methods
