---
title: "VS Code API: <a name=\"TestMessage\"></a><span class=\"code-item\" id=4648>TestMessage</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestMessage\"></a><span class=\"code-item\" id=4648>TestMessage</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-611.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-613.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestMessage"></a><span class="code-item" id=4648>TestMessage</span> (cont. 4).

## <a name="TestMessage"></a><span class="code-item" id=4648>TestMessage</span> (cont. 4)

<a name="TestMessage.location"></a><span class="ts" id=4660 data-target="#details-4660" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">location</span><span>?</span><span>: </span><a class="type-ref" href="#Location">Location</a></span>
<div class="details collapse" id="details-4660">
<div class="comment"><p>Associated file location.</p>
</div>
</div>

<a name="TestMessage.message"></a><span class="ts" id=4657 data-target="#details-4657" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-4657">
<div class="comment"><p>Human-readable message text to display.</p>
</div>
</div>

<a name="TestMessage.stackTrace"></a><span class="ts" id=4662 data-target="#details-4662" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">stackTrace</span><span>?</span><span>: </span><a class="type-ref" href="#TestMessageStackFrame">TestMessageStackFrame</a>[]</span>
<div class="details collapse" id="details-4662">
<div class="comment"><p>The stack trace associated with the message or failure.</p>
</div>
</div>

## <a name="TestMessageStackFrame"></a><span class="code-item" id=4639>TestMessageStackFrame</span>

<div class="comment"><p>A stack frame found in the <a href="#TestMessage.stackTrace">TestMessage.stackTrace</a>.</p>
</div>

#### Constructors

<a name="TestMessageStackFrame.TestMessageStackFrame"></a><span class="ts" id=4641 data-target="#details-4641" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TestMessageStackFrame</span><span>(</span><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">uri</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">position</span><span>?</span><span>: </span><a class="type-ref" href="#Position">Position</a><span>)</span><span>: </span><a class="type-ref" href="#TestMessageStackFrame">TestMessageStackFrame</a></span>
<div class="details collapse" id="details-4641">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The name of the stack frame</p>
</div></td></tr>
<tr><td><span class="ident">uri</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">position</span><span>?</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The position of the stack frame within the file</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TestMessageStackFrame">TestMessageStackFrame</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
