---
title: "VS Code API: <a name=\"TestMessage\"></a><span class=\"code-item\" id=4648>TestMessage</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestMessage\"></a><span class=\"code-item\" id=4648>TestMessage</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-609.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-611.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestMessage"></a><span class="code-item" id=4648>TestMessage</span>.

## <a name="TestMessage"></a><span class="code-item" id=4648>TestMessage</span>

<div class="comment"><p>Message associated with the test state. Can be linked to a specific
source range -- useful for assertion failures, for example.</p>
</div>

#### Static

<a name="TestMessage.diff"></a><span class="ts" id=4650 data-target="#details-4650" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">diff</span><span>(</span><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a>, <span class="ident">expected</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">actual</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#TestMessage">TestMessage</a></span>
<div class="details collapse" id="details-4650">
<div class="comment"><p>Creates a new TestMessage that will present as a diff in the editor.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></td><td><div class="comment"><p>Message to display to the user.</p>
</div></td></tr>
<tr><td><span class="ident">expected</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Expected output.</p>
</div></td></tr>
<tr><td><span class="ident">actual</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Actual output.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TestMessage">TestMessage</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Constructors

## <a name="TestMessage"></a><span class="code-item" id=4648>TestMessage</span> (cont. 1)

<a name="TestMessage.TestMessage"></a><span class="ts" id=4655 data-target="#details-4655" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TestMessage</span><span>(</span><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a><span>)</span><span>: </span><a class="type-ref" href="#TestMessage">TestMessage</a></span>
<div class="details collapse" id="details-4655">
<div class="comment"><p>Creates a new TestMessage instance.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></td><td><div class="comment"><p>The message to show to the user.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TestMessage">TestMessage</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="TestMessage.actualOutput"></a><span class="ts" id=4659 data-target="#details-4659" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">actualOutput</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4659">
<div class="comment"><p>Actual test output. If given with <a href="#TestMessage.expectedOutput">expectedOutput </a>, a diff view will be shown.</p>
</div>
</div>
