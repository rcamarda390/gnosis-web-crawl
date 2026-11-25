---
title: "VS Code API: <a name=\"TestRun\"></a><span class=\"code-item\" id=4566>TestRun</span> (cont. 7)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestRun\"></a><span class=\"code-item\" id=4566>TestRun</span> (cont. 7)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-616.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-618.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestRun"></a><span class="code-item" id=4566>TestRun</span> (cont. 7).

## <a name="TestRun"></a><span class="code-item" id=4566>TestRun</span> (cont. 7)

<a name="TestRun.skipped"></a><span class="ts" id=4577 data-target="#details-4577" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">skipped</span><span>(</span><span class="ident">test</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4577">
<div class="comment"><p>Indicates a test has been skipped.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">test</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a></td><td><div class="comment"><p>Test item to update.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

<a name="TestRun.started"></a><span class="ts" id=4574 data-target="#details-4574" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">started</span><span>(</span><span class="ident">test</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4574">
<div class="comment"><p>Indicates a test has started running.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">test</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a></td><td><div class="comment"><p>Test item to update.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TestRunProfile"></a><span class="code-item" id=4484>TestRunProfile</span>

<div class="comment"><p>A TestRunProfile describes one way to execute tests in a <a href="#TestController">TestController</a>.</p>
</div>

#### Events

<a name="TestRunProfile.onDidChangeDefault"></a><span class="ts" id=4488 data-target="#details-4488" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeDefault</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">boolean</span>&gt;</span>
<div class="details collapse" id="details-4488">
<div class="comment"><p>Fired when a user has changed whether this is a default profile. The
event contains the new value of <a href="#TestRunProfile.isDefault">isDefault</a></p>
</div>
</div>

#### Properties

<a name="TestRunProfile.configureHandler"></a><span class="ts" id=4491 data-target="#details-4491" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">configureHandler</span><span>: </span>() =&gt; <span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4491">
<div class="comment"><p>If this method is present, a configuration gear will be present in the
UI, and this method will be invoked when it&#39;s clicked. When called,
you can take other editor actions, such as showing a quick pick or
opening a configuration file.</p>
</div>
<div class="comment"></div>
<div class="signature variable-declaration-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
