---
title: "VS Code API: <a name=\"TestRunProfile\"></a><span class=\"code-item\" id=4484>TestRunProfile</span> (cont. 7)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestRunProfile\"></a><span class=\"code-item\" id=4484>TestRunProfile</span> (cont. 7)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-620.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-622.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestRunProfile"></a><span class="code-item" id=4484>TestRunProfile</span> (cont. 7).

## <a name="TestRunProfile"></a><span class="code-item" id=4484>TestRunProfile</span> (cont. 7)

<a name="TestRunProfile.runHandler"></a><span class="ts" id=4494 data-target="#details-4494" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">runHandler</span><span>: </span>(request: <a class="type-ref" href="#TestRunRequest">TestRunRequest</a>, token: <a class="type-ref" href="#CancellationToken">CancellationToken</a>) =&gt; <span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-4494">
<div class="comment"><p>Handler called to start a test run. When invoked, the function should call
<a href="#TestController.createTestRun">TestController.createTestRun</a> at least once, and all test runs
associated with the request should be created before the function returns
or the returned promise is resolved.</p>
<p>If <a href="#TestRunProfile.supportsContinuousRun">supportsContinuousRun</a> is set, then <a href="#TestRunRequest.continuous">TestRunRequest.continuous</a>
may be <code>true</code>. In this case, the profile should observe changes to
source code and create new test runs by calling <a href="#TestController.createTestRun">TestController.createTestRun</a>,
until the cancellation is requested on the <code>token</code>.</p>
</div>
<div class="comment"></div>
<div class="signature variable-declaration-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">request</span><span>: </span><a class="type-ref" href="#TestRunRequest">TestRunRequest</a></td><td><div class="comment"><p>Request information for the test run.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>Token that signals the used asked to abort the
test run. If cancellation is requested on this token, all <a href="#TestRun">TestRun</a>

## <a name="TestRunProfile"></a><span class="code-item" id=4484>TestRunProfile</span> (cont. 8)

instances associated with the request will be
automatically cancelled as well.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

<a name="TestRunProfile.supportsContinuousRun"></a><span class="ts" id=4489 data-target="#details-4489" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">supportsContinuousRun</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4489">
<div class="comment"><p>Whether this profile supports continuous running of requests. If so,
then <a href="#TestRunRequest.continuous">TestRunRequest.continuous</a> may be set to <code>true</code>. Defaults
to false.</p>
</div>
</div>

<a name="TestRunProfile.tag"></a><span class="ts" id=4490 data-target="#details-4490" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tag</span><span>: </span><a class="type-ref" href="#TestTag">TestTag</a></span>
<div class="details collapse" id="details-4490">
<div class="comment"><p>Associated tag for the profile. If this is set, only <a href="#TestItem">TestItem</a>
instances with the same tag will be eligible to execute in this profile.</p>
</div>
</div>

#### Methods
