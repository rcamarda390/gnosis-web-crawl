---
title: "VS Code API: <a name=\"TestRun\"></a><span class=\"code-item\" id=4566>TestRun</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestRun\"></a><span class=\"code-item\" id=4566>TestRun</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-614.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-616.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestRun"></a><span class="code-item" id=4566>TestRun</span> (cont. 3).

## <a name="TestRun"></a><span class="code-item" id=4566>TestRun</span> (cont. 3)

<a name="TestRun.end"></a><span class="ts" id=4602 data-target="#details-4602" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">end</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4602">
<div class="comment"><p>Signals the end of the test run. Any tests included in the run whose
states have not been updated will have their state reset.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

<a name="TestRun.enqueued"></a><span class="ts" id=4571 data-target="#details-4571" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">enqueued</span><span>(</span><span class="ident">test</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4571">
<div class="comment"><p>Indicates a test is queued for later execution.</p>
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

## <a name="TestRun"></a><span class="code-item" id=4566>TestRun</span> (cont. 4)

<a name="TestRun.errored"></a><span class="ts" id=4585 data-target="#details-4585" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">errored</span><span>(</span><span class="ident">test</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a>, <span class="ident">message</span><span>: </span><a class="type-ref" href="#TestMessage">TestMessage</a> &#124; readonly <a class="type-ref" href="#TestMessage">TestMessage</a>[], <span class="ident">duration</span><span>?</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4585">
<div class="comment"><p>Indicates a test has errored. You should pass one or more
<a href="#TestMessage">TestMessages</a> to describe the failure. This differs
from the &quot;failed&quot; state in that it indicates a test that couldn&#39;t be
executed at all, from a compilation error for example.</p>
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
