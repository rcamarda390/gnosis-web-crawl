---
title: "VS Code API: <a name=\"SnippetTextEdit\"></a><span class=\"code-item\" id=914>SnippetTextEdit</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SnippetTextEdit\"></a><span class=\"code-item\" id=914>SnippetTextEdit</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-526.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-528.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SnippetTextEdit"></a><span class="code-item" id=914>SnippetTextEdit</span> (cont. 3).

## <a name="SnippetTextEdit"></a><span class="code-item" id=914>SnippetTextEdit</span> (cont. 3)

<a name="SnippetTextEdit.range"></a><span class="ts" id=927 data-target="#details-927" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-927">
<div class="comment"><p>The range this edit applies to.</p>
</div>
</div>

<a name="SnippetTextEdit.snippet"></a><span class="ts" id=928 data-target="#details-928" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">snippet</span><span>: </span><a class="type-ref" href="#SnippetString">SnippetString</a></span>
<div class="details collapse" id="details-928">
<div class="comment"><p>The <a href="#SnippetString">snippet</a> this edit will perform.</p>
</div>
</div>

## <a name="SourceBreakpoint"></a><span class="code-item" id=4194>SourceBreakpoint</span>

<div class="comment"><p>A breakpoint specified by a source location.</p>
</div>

#### Constructors

## <a name="SourceBreakpoint"></a><span class="code-item" id=4194>SourceBreakpoint</span> (cont. 1)

<a name="SourceBreakpoint.SourceBreakpoint"></a><span class="ts" id=4196 data-target="#details-4196" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SourceBreakpoint</span><span>(</span><span class="ident">location</span><span>: </span><a class="type-ref" href="#Location">Location</a>, <span class="ident">enabled</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span>, <span class="ident">condition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">hitCondition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">logMessage</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#SourceBreakpoint">SourceBreakpoint</a></span>
<div class="details collapse" id="details-4196">
<div class="comment"><p>Create a new breakpoint for a source location.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">location</span><span>: </span><a class="type-ref" href="#Location">Location</a></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">enabled</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">condition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">hitCondition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">logMessage</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
