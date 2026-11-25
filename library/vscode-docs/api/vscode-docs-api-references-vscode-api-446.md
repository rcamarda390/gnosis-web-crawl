---
title: "VS Code API: <a name=\"NotebookRange\"></a><span class=\"code-item\" id=3811>NotebookRange</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookRange\"></a><span class=\"code-item\" id=3811>NotebookRange</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-445.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-447.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookRange"></a><span class="code-item" id=3811>NotebookRange</span>.

## <a name="NotebookRange"></a><span class="code-item" id=3811>NotebookRange</span>

<div class="comment"><p>A notebook range represents an ordered pair of two cell indices.
It is guaranteed that start is less than or equal to end.</p>
</div>

#### Constructors

<a name="NotebookRange.NotebookRange"></a><span class="ts" id=3813 data-target="#details-3813" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">NotebookRange</span><span>(</span><span class="ident">start</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">end</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#NotebookRange">NotebookRange</a></span>
<div class="details collapse" id="details-3813">
<div class="comment"><p>Create a new notebook range. If <code>start</code> is not
before or equal to <code>end</code>, the values will be swapped.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">start</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>start index</p>
</div></td></tr>
<tr><td><span class="ident">end</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>end index.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookRange">NotebookRange</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="NotebookRange.end"></a><span class="ts" id=3817 data-target="#details-3817" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">end</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3817">
<div class="comment"><p>The exclusive end index of this range (zero-based).</p>
</div>
</div>

## <a name="NotebookRange"></a><span class="code-item" id=3811>NotebookRange</span> (cont. 1)

<a name="NotebookRange.isEmpty"></a><span class="ts" id=3818 data-target="#details-3818" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isEmpty</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3818">
<div class="comment"><p><code>true</code> if <code>start</code> and <code>end</code> are equal.</p>
</div>
</div>

<a name="NotebookRange.start"></a><span class="ts" id=3816 data-target="#details-3816" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">start</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3816">
<div class="comment"><p>The zero-based start index of this range.</p>
</div>
</div>

#### Methods
