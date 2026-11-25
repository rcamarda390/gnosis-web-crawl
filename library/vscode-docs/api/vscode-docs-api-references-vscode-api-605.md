---
title: "VS Code API: <a name=\"TestCoverageCount\"></a><span class=\"code-item\" id=4663>TestCoverageCount</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestCoverageCount\"></a><span class=\"code-item\" id=4663>TestCoverageCount</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-604.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-606.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestCoverageCount"></a><span class="code-item" id=4663>TestCoverageCount</span>.

## <a name="TestCoverageCount"></a><span class="code-item" id=4663>TestCoverageCount</span>

<div class="comment"><p>A class that contains information about a covered resource. A count can
be give for lines, branches, and declarations in a file.</p>
</div>

#### Constructors

<a name="TestCoverageCount.TestCoverageCount"></a><span class="ts" id=4665 data-target="#details-4665" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TestCoverageCount</span><span>(</span><span class="ident">covered</span><span>: </span><span class="type-intrinsic">number</span>, <span class="ident">total</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#TestCoverageCount">TestCoverageCount</a></span>
<div class="details collapse" id="details-4665">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">covered</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>Value for <a href="#TestCoverageCount.covered">TestCoverageCount.covered</a></p>
</div></td></tr>
<tr><td><span class="ident">total</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>Value for <a href="#TestCoverageCount.total">TestCoverageCount.total</a></p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TestCoverageCount">TestCoverageCount</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="TestCoverageCount.covered"></a><span class="ts" id=4668 data-target="#details-4668" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">covered</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-4668">
<div class="comment"><p>Number of items covered in the file.</p>
</div>
</div>

## <a name="TestCoverageCount"></a><span class="code-item" id=4663>TestCoverageCount</span> (cont. 1)

<a name="TestCoverageCount.total"></a><span class="ts" id=4669 data-target="#details-4669" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">total</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-4669">
<div class="comment"><p>Total number of covered items in the file.</p>
</div>
</div>
