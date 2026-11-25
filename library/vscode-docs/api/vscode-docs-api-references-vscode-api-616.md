---
title: "VS Code API: <a name=\"TestRun\"></a><span class=\"code-item\" id=4566>TestRun</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestRun\"></a><span class=\"code-item\" id=4566>TestRun</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-615.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-617.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestRun"></a><span class="code-item" id=4566>TestRun</span> (cont. 5).

## <a name="TestRun"></a><span class="code-item" id=4566>TestRun</span> (cont. 5)

<a name="TestRun.failed"></a><span class="ts" id=4580 data-target="#details-4580" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">failed</span><span>(</span><span class="ident">test</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a>, <span class="ident">message</span><span>: </span><a class="type-ref" href="#TestMessage">TestMessage</a> &#124; readonly <a class="type-ref" href="#TestMessage">TestMessage</a>[], <span class="ident">duration</span><span>?</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4580">
<div class="comment"><p>Indicates a test has failed. You should pass one or more
<a href="#TestMessage">TestMessages</a> to describe the failure.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">test</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a></td><td><div class="comment"><p>Test item to update.</p>
</div></td></tr>
<tr><td><span class="ident">message</span><span>: </span><a class="type-ref" href="#TestMessage">TestMessage</a> &#124; readonly <a class="type-ref" href="#TestMessage">TestMessage</a>[]</td><td><div class="comment"><p>Messages associated with the test failure.</p>
</div></td></tr>
<tr><td><span class="ident">duration</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>How long the test took to execute, in milliseconds.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TestRun"></a><span class="code-item" id=4566>TestRun</span> (cont. 6)

<a name="TestRun.passed"></a><span class="ts" id=4590 data-target="#details-4590" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">passed</span><span>(</span><span class="ident">test</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a>, <span class="ident">duration</span><span>?</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4590">
<div class="comment"><p>Indicates a test has passed.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">test</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a></td><td><div class="comment"><p>Test item to update.</p>
</div></td></tr>
<tr><td><span class="ident">duration</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>How long the test took to execute, in milliseconds.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
