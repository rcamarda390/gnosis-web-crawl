---
title: "VS Code API: <a name=\"TestRun\"></a><span class=\"code-item\" id=4566>TestRun</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestRun\"></a><span class=\"code-item\" id=4566>TestRun</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-613.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-615.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestRun"></a><span class="code-item" id=4566>TestRun</span> (cont. 1).

## <a name="TestRun"></a><span class="code-item" id=4566>TestRun</span> (cont. 1)

<a name="TestRun.token"></a><span class="ts" id=4568 data-target="#details-4568" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></span>
<div class="details collapse" id="details-4568">
<div class="comment"><p>A cancellation token which will be triggered when the test run is
canceled from the UI.</p>
</div>
</div>

#### Methods

<a name="TestRun.addCoverage"></a><span class="ts" id=4599 data-target="#details-4599" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">addCoverage</span><span>(</span><span class="ident">fileCoverage</span><span>: </span><a class="type-ref" href="#FileCoverage">FileCoverage</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4599">
<div class="comment"><p>Adds coverage for a file in the run.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">fileCoverage</span><span>: </span><a class="type-ref" href="#FileCoverage">FileCoverage</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TestRun"></a><span class="code-item" id=4566>TestRun</span> (cont. 2)

<a name="TestRun.appendOutput"></a><span class="ts" id=4594 data-target="#details-4594" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appendOutput</span><span>(</span><span class="ident">output</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">location</span><span>?</span><span>: </span><a class="type-ref" href="#Location">Location</a>, <span class="ident">test</span><span>?</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4594">
<div class="comment"><p>Appends raw output from the test runner. On the user&#39;s request, the
output will be displayed in a terminal. ANSI escape sequences,
such as colors and text styles, are supported. New lines must be given
as CRLF (<code>\r\n</code>) rather than LF (<code>\n</code>).</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">output</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Output text to append.</p>
</div></td></tr>
<tr><td><span class="ident">location</span><span>?</span><span>: </span><a class="type-ref" href="#Location">Location</a></td><td><div class="comment"><p>Indicate that the output was logged at the given
location.</p>
</div></td></tr>
<tr><td><span class="ident">test</span><span>?</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a></td><td><div class="comment"><p>Test item to associate the output with.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
