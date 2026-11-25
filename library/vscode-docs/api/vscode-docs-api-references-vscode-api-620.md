---
title: "VS Code API: <a name=\"TestRunProfile\"></a><span class=\"code-item\" id=4484>TestRunProfile</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestRunProfile\"></a><span class=\"code-item\" id=4484>TestRunProfile</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-619.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-621.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestRunProfile"></a><span class="code-item" id=4484>TestRunProfile</span> (cont. 5).

## <a name="TestRunProfile"></a><span class="code-item" id=4484>TestRunProfile</span> (cont. 5)

<a name="TestRunProfile.loadDetailedCoverageForTest"></a><span class="ts" id=4505 data-target="#details-4505" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">loadDetailedCoverageForTest</span><span>?</span><span>: </span>(testRun: <a class="type-ref" href="#TestRun">TestRun</a>, fileCoverage: <a class="type-ref" href="#FileCoverage">FileCoverage</a>, fromTestItem: <a class="type-ref" href="#TestItem">TestItem</a>, token: <a class="type-ref" href="#CancellationToken">CancellationToken</a>) =&gt; <span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#FileCoverageDetail">FileCoverageDetail</a>[]&gt;</span>
<div class="details collapse" id="details-4505">
<div class="comment"><p>An extension-provided function that provides detailed statement and
function-level coverage for a single test in a file. This is the per-test
sibling of <a href="#TestRunProfile.loadDetailedCoverage">TestRunProfile.loadDetailedCoverage</a>, called only if
a test item is provided in <a href="#FileCoverage.includesTests">FileCoverage.includesTests</a> and only
for files where such data is reported.</p>
<p>Often <a href="#TestRunProfile.loadDetailedCoverage">TestRunProfile.loadDetailedCoverage</a> will be called first
when a user opens a file, and then this method will be called if they
drill down into specific per-test coverage information. This method
should then return coverage data only for statements and declarations
executed by the specific test during the run.</p>
<p>The <a href="#FileCoverage">FileCoverage</a> object passed to this function is the same
instance emitted on <a href="#TestRun.addCoverage">TestRun.addCoverage</a> calls associated with this profile.</p>
</div>
<div class="comment"></div>
<div class="signature variable-declaration-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>

## <a name="TestRunProfile"></a><span class="code-item" id=4484>TestRunProfile</span> (cont. 6)

<tr><td><span class="ident">testRun</span><span>: </span><a class="type-ref" href="#TestRun">TestRun</a></td><td><div class="comment"><p>The test run that generated the coverage data.</p>
</div></td></tr>
<tr><td><span class="ident">fileCoverage</span><span>: </span><a class="type-ref" href="#FileCoverage">FileCoverage</a></td><td><div class="comment"><p>The file coverage object to load detailed coverage for.</p>
</div></td></tr>
<tr><td><span class="ident">fromTestItem</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a></td><td><div class="comment"><p>The test item to request coverage information for.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token that indicates the operation should be cancelled.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#FileCoverageDetail">FileCoverageDetail</a>[]&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
