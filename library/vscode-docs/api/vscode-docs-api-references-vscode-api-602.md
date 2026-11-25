---
title: "VS Code API: <a name=\"TestController\"></a><span class=\"code-item\" id=4514>TestController</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestController\"></a><span class=\"code-item\" id=4514>TestController</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-601.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-603.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestController"></a><span class="code-item" id=4514>TestController</span> (cont. 3).

## <a name="TestController"></a><span class="code-item" id=4514>TestController</span> (cont. 3)

<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Methods

## <a name="TestController"></a><span class="code-item" id=4514>TestController</span> (cont. 4)

<a name="TestController.createRunProfile"></a><span class="ts" id=4519 data-target="#details-4519" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createRunProfile</span><span>(</span><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">kind</span><span>: </span><a class="type-ref" href="#TestRunProfileKind">TestRunProfileKind</a>, <span class="ident">runHandler</span><span>: </span>(request: <a class="type-ref" href="#TestRunRequest">TestRunRequest</a>, token: <a class="type-ref" href="#CancellationToken">CancellationToken</a>) =&gt; <span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;, <span class="ident">isDefault</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span>, <span class="ident">tag</span><span>?</span><span>: </span><a class="type-ref" href="#TestTag">TestTag</a>, <span class="ident">supportsContinuousRun</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><a class="type-ref" href="#TestRunProfile">TestRunProfile</a></span>
<div class="details collapse" id="details-4519">
<div class="comment"><p>Creates a profile used for running tests. Extensions must create
at least one profile in order for tests to be run.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A human-readable label for this profile.</p>
</div></td></tr>
<tr><td><span class="ident">kind</span><span>: </span><a class="type-ref" href="#TestRunProfileKind">TestRunProfileKind</a></td><td><div class="comment"><p>Configures what kind of execution this profile manages.</p>
</div></td></tr>

## <a name="TestController"></a><span class="code-item" id=4514>TestController</span> (cont. 5)

<tr><td><span class="ident">runHandler</span><span>: </span>(request: <a class="type-ref" href="#TestRunRequest">TestRunRequest</a>, token: <a class="type-ref" href="#CancellationToken">CancellationToken</a>) =&gt; <span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>Function called to start a test run.</p>
</div></td></tr>
<tr><td><span class="ident">isDefault</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>Whether this is the default action for its kind.</p>
</div></td></tr>
<tr><td><span class="ident">tag</span><span>?</span><span>: </span><a class="type-ref" href="#TestTag">TestTag</a></td><td><div class="comment"><p>Profile test tag.</p>
</div></td></tr>
<tr><td><span class="ident">supportsContinuousRun</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>Whether the profile supports continuous running.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TestRunProfile">TestRunProfile</a></td><td><div class="comment"><p>An instance of a <a href="#TestRunProfile">TestRunProfile</a>, which is automatically
associated with this controller.</p>
</div></td></tr>
</table>
</div>
</div>
