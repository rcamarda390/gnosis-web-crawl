---
title: "VS Code API: <a name=\"TestRunRequest\"></a><span class=\"code-item\" id=4553>TestRunRequest</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestRunRequest\"></a><span class=\"code-item\" id=4553>TestRunRequest</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-622.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-624.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestRunRequest"></a><span class="code-item" id=4553>TestRunRequest</span> (cont. 1).

## <a name="TestRunRequest"></a><span class="code-item" id=4553>TestRunRequest</span> (cont. 1)

<a name="TestRunRequest.TestRunRequest"></a><span class="ts" id=4555 data-target="#details-4555" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TestRunRequest</span><span>(</span><span class="ident">include</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#TestItem">TestItem</a>[], <span class="ident">exclude</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#TestItem">TestItem</a>[], <span class="ident">profile</span><span>?</span><span>: </span><a class="type-ref" href="#TestRunProfile">TestRunProfile</a>, <span class="ident">continuous</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span>, <span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><a class="type-ref" href="#TestRunRequest">TestRunRequest</a></span>
<div class="details collapse" id="details-4555">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">include</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#TestItem">TestItem</a>[]</td><td><div class="comment"><p>Array of specific tests to run, or undefined to run all tests</p>
</div></td></tr>
<tr><td><span class="ident">exclude</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#TestItem">TestItem</a>[]</td><td><div class="comment"><p>An array of tests to exclude from the run.</p>
</div></td></tr>
<tr><td><span class="ident">profile</span><span>?</span><span>: </span><a class="type-ref" href="#TestRunProfile">TestRunProfile</a></td><td><div class="comment"><p>The run profile used for this request.</p>
</div></td></tr>

## <a name="TestRunRequest"></a><span class="code-item" id=4553>TestRunRequest</span> (cont. 2)

<tr><td><span class="ident">continuous</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>Whether to run tests continuously as source changes.</p>
</div></td></tr>
<tr><td><span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>Whether to preserve the user&#39;s focus when the run is started</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TestRunRequest">TestRunRequest</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="TestRunRequest.continuous"></a><span class="ts" id=4564 data-target="#details-4564" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">continuous</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4564">
<div class="comment"><p>Whether the profile should run continuously as source code changes. Only
relevant for profiles that set <a href="#TestRunProfile.supportsContinuousRun">TestRunProfile.supportsContinuousRun</a>.</p>
</div>
</div>

<a name="TestRunRequest.exclude"></a><span class="ts" id=4562 data-target="#details-4562" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">exclude</span><span>: </span>readonly <a class="type-ref" href="#TestItem">TestItem</a>[]</span>
<div class="details collapse" id="details-4562">
<div class="comment"><p>An array of tests the user has marked as excluded from the test included
in this run; exclusions should apply after inclusions.</p>
<p>May be omitted if no exclusions were requested. Test controllers should
not run excluded tests or any children of excluded tests.</p>
</div>
</div>
