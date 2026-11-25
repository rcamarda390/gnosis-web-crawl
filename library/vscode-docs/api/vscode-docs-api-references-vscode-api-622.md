---
title: "VS Code API: <a name=\"TestRunProfile\"></a><span class=\"code-item\" id=4484>TestRunProfile</span> (cont. 9)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestRunProfile\"></a><span class=\"code-item\" id=4484>TestRunProfile</span> (cont. 9)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-621.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-623.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestRunProfile"></a><span class="code-item" id=4484>TestRunProfile</span> (cont. 9).

## <a name="TestRunProfile"></a><span class="code-item" id=4484>TestRunProfile</span> (cont. 9)

<a name="TestRunProfile.dispose"></a><span class="ts" id=4513 data-target="#details-4513" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4513">
<div class="comment"><p>Deletes the run profile.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TestRunProfileKind"></a><span class="code-item" id=4475>TestRunProfileKind</span>

<div class="comment"><p>The kind of executions that <a href="#TestRunProfile">TestRunProfiles</a> control.</p>
</div>

#### Enumeration Members

<a name="TestRunProfileKind.Run"></a><span class="ts" id=4476 data-target="#details-4476" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Run</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-4476">
<div class="comment"><p>The <code>Run</code> test profile kind.</p>
</div>
</div>

<a name="TestRunProfileKind.Debug"></a><span class="ts" id=4477 data-target="#details-4477" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Debug</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-4477">
<div class="comment"><p>The <code>Debug</code> test profile kind.</p>
</div>
</div>

<a name="TestRunProfileKind.Coverage"></a><span class="ts" id=4478 data-target="#details-4478" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Coverage</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-4478">
<div class="comment"><p>The <code>Coverage</code> test profile kind.</p>
</div>
</div>

## <a name="TestRunRequest"></a><span class="code-item" id=4553>TestRunRequest</span>

<div class="comment"><p>A TestRunRequest is a precursor to a <a href="#TestRun">TestRun</a>, which in turn is
created by passing a request to <a href="#TestController.createTestRun">TestController.createTestRun</a>. The
TestRunRequest contains information about which tests should be run, which
should not be run, and how they are run (via the <a href="#TestRunRequest.profile">profile</a>).</p>
<p>In general, TestRunRequests are created by the editor and pass to
<a href="#TestRunProfile.runHandler">TestRunProfile.runHandler</a>, however you can also create test
requests and runs outside of the <code>runHandler</code>.</p>
</div>

#### Constructors
