---
title: "VS Code API: <a name=\"TestRunProfile\"></a><span class=\"code-item\" id=4484>TestRunProfile</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestRunProfile\"></a><span class=\"code-item\" id=4484>TestRunProfile</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-618.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-620.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestRunProfile"></a><span class="code-item" id=4484>TestRunProfile</span> (cont. 3).

## <a name="TestRunProfile"></a><span class="code-item" id=4484>TestRunProfile</span> (cont. 3)

<a name="TestRunProfile.loadDetailedCoverage"></a><span class="ts" id=4499 data-target="#details-4499" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">loadDetailedCoverage</span><span>?</span><span>: </span>(testRun: <a class="type-ref" href="#TestRun">TestRun</a>, fileCoverage: <a class="type-ref" href="#FileCoverage">FileCoverage</a>, token: <a class="type-ref" href="#CancellationToken">CancellationToken</a>) =&gt; <span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#FileCoverageDetail">FileCoverageDetail</a>[]&gt;</span>
<div class="details collapse" id="details-4499">
<div class="comment"><p>An extension-provided function that provides detailed statement and
function-level coverage for a file. The editor will call this when more
detail is needed for a file, such as when it&#39;s opened in an editor or
expanded in the <strong>Test Coverage</strong> view.</p>
<p>The <a href="#FileCoverage">FileCoverage</a> object passed to this function is the same instance
emitted on <a href="#TestRun.addCoverage">TestRun.addCoverage</a> calls associated with this profile.</p>
</div>
<div class="comment"></div>
<div class="signature variable-declaration-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">testRun</span><span>: </span><a class="type-ref" href="#TestRun">TestRun</a></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">fileCoverage</span><span>: </span><a class="type-ref" href="#FileCoverage">FileCoverage</a></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="TestRunProfile"></a><span class="code-item" id=4484>TestRunProfile</span> (cont. 4)

<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#FileCoverageDetail">FileCoverageDetail</a>[]&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
