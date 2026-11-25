---
title: "VS Code API: <a name=\"FileCoverage\"></a><span class=\"code-item\" id=4670>FileCoverage</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileCoverage\"></a><span class=\"code-item\" id=4670>FileCoverage</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-298.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-300.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileCoverage"></a><span class="code-item" id=4670>FileCoverage</span>.

## <a name="FileCoverage"></a><span class="code-item" id=4670>FileCoverage</span>

<div class="comment"><p>Contains coverage metadata for a file.</p>
</div>

#### Static

<a name="FileCoverage.fromDetails"></a><span class="ts" id=4672 data-target="#details-4672" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">fromDetails</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">details</span><span>: </span>readonly <a class="type-ref" href="#FileCoverageDetail">FileCoverageDetail</a>[]<span>)</span><span>: </span><a class="type-ref" href="#FileCoverage">FileCoverage</a></span>
<div class="details collapse" id="details-4672">
<div class="comment"><p>Creates a <a href="#FileCoverage">FileCoverage</a> instance with counts filled in from
the coverage details.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>Covered file URI</p>
</div></td></tr>
<tr><td><span class="ident">details</span><span>: </span>readonly <a class="type-ref" href="#FileCoverageDetail">FileCoverageDetail</a>[]</td><td><div class="comment"><p>Detailed coverage information</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#FileCoverage">FileCoverage</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Constructors

## <a name="FileCoverage"></a><span class="code-item" id=4670>FileCoverage</span> (cont. 1)

<a name="FileCoverage.FileCoverage"></a><span class="ts" id=4676 data-target="#details-4676" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">FileCoverage</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">statementCoverage</span><span>: </span><a class="type-ref" href="#TestCoverageCount">TestCoverageCount</a>, <span class="ident">branchCoverage</span><span>?</span><span>: </span><a class="type-ref" href="#TestCoverageCount">TestCoverageCount</a>, <span class="ident">declarationCoverage</span><span>?</span><span>: </span><a class="type-ref" href="#TestCoverageCount">TestCoverageCount</a>, <span class="ident">includesTests</span><span>?</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a>[]<span>)</span><span>: </span><a class="type-ref" href="#FileCoverage">FileCoverage</a></span>
<div class="details collapse" id="details-4676">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>Covered file URI</p>
</div></td></tr>
<tr><td><span class="ident">statementCoverage</span><span>: </span><a class="type-ref" href="#TestCoverageCount">TestCoverageCount</a></td><td><div class="comment"><p>Statement coverage information. If the reporter
does not provide statement coverage information, this can instead be
used to represent line coverage.</p>
</div></td></tr>
<tr><td><span class="ident">branchCoverage</span><span>?</span><span>: </span><a class="type-ref" href="#TestCoverageCount">TestCoverageCount</a></td><td><div class="comment"><p>Branch coverage information</p>
</div></td></tr>
