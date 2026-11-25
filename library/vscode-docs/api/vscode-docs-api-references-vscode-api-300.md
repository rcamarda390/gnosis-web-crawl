---
title: "VS Code API: <a name=\"FileCoverage\"></a><span class=\"code-item\" id=4670>FileCoverage</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileCoverage\"></a><span class=\"code-item\" id=4670>FileCoverage</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-299.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-301.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileCoverage"></a><span class="code-item" id=4670>FileCoverage</span> (cont. 2).

## <a name="FileCoverage"></a><span class="code-item" id=4670>FileCoverage</span> (cont. 2)

<tr><td><span class="ident">declarationCoverage</span><span>?</span><span>: </span><a class="type-ref" href="#TestCoverageCount">TestCoverageCount</a></td><td><div class="comment"><p>Declaration coverage information</p>
</div></td></tr>
<tr><td><span class="ident">includesTests</span><span>?</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a>[]</td><td><div class="comment"><p>Test cases included in this coverage report, see <a href="#FileCoverage.includesTests">FileCoverage.includesTests</a></p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#FileCoverage">FileCoverage</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="FileCoverage.branchCoverage"></a><span class="ts" id=4684 data-target="#details-4684" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">branchCoverage</span><span>?</span><span>: </span><a class="type-ref" href="#TestCoverageCount">TestCoverageCount</a></span>
<div class="details collapse" id="details-4684">
<div class="comment"><p>Branch coverage information.</p>
</div>
</div>

<a name="FileCoverage.declarationCoverage"></a><span class="ts" id=4685 data-target="#details-4685" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">declarationCoverage</span><span>?</span><span>: </span><a class="type-ref" href="#TestCoverageCount">TestCoverageCount</a></span>
<div class="details collapse" id="details-4685">
<div class="comment"><p>Declaration coverage information. Depending on the reporter and
language, this may be types such as functions, methods, or namespaces.</p>
</div>
</div>

## <a name="FileCoverage"></a><span class="code-item" id=4670>FileCoverage</span> (cont. 3)

<a name="FileCoverage.includesTests"></a><span class="ts" id=4686 data-target="#details-4686" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">includesTests</span><span>?</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a>[]</span>
<div class="details collapse" id="details-4686">
<div class="comment"><p>A list of <a href="#TestItem">test cases</a> that generated coverage in this
file. If set, then <a href="#TestRunProfile.loadDetailedCoverageForTest">TestRunProfile.loadDetailedCoverageForTest</a>
should also be defined in order to retrieve detailed coverage information.</p>
</div>
</div>

<a name="FileCoverage.statementCoverage"></a><span class="ts" id=4683 data-target="#details-4683" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">statementCoverage</span><span>: </span><a class="type-ref" href="#TestCoverageCount">TestCoverageCount</a></span>
<div class="details collapse" id="details-4683">
<div class="comment"><p>Statement coverage information. If the reporter does not provide statement
coverage information, this can instead be used to represent line coverage.</p>
</div>
</div>

<a name="FileCoverage.uri"></a><span class="ts" id=4682 data-target="#details-4682" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4682">
<div class="comment"><p>File URI.</p>
</div>
</div>

## <a name="FileCoverageDetail"></a><span class="code-item" id=4714>FileCoverageDetail</span>

<div class="comment"><p>Coverage details returned from <a href="#TestRunProfile.loadDetailedCoverage">TestRunProfile.loadDetailedCoverage</a>.</p>
</div>

<a name="FileCoverageDetail"></a><span class="ts" id=4714 data-target="#details-4714" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">FileCoverageDetail</span><span>: </span><a class="type-ref" href="#StatementCoverage">StatementCoverage</a> &#124; <a class="type-ref" href="#DeclarationCoverage">DeclarationCoverage</a></span>
