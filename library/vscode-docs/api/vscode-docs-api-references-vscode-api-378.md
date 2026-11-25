---
title: "VS Code API: <a name=\"LanguageModelError\"></a><span class=\"code-item\" id=5022>LanguageModelError</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelError\"></a><span class=\"code-item\" id=5022>LanguageModelError</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-377.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-379.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelError"></a><span class="code-item" id=5022>LanguageModelError</span>.

## <a name="LanguageModelError"></a><span class="code-item" id=5022>LanguageModelError</span>

<div class="comment"><p>An error type for language model specific errors.</p>
<p>Consumers of language models should check the code property to determine specific
failure causes, like <code>if(someError.code === vscode.LanguageModelError.NotFound.name) {...}</code>
for the case of referring to an unknown language model. For unspecified errors the <code>cause</code>-property
will contain the actual error.</p>
</div>

#### Static

<a name="LanguageModelError.Blocked"></a><span class="ts" id=5027 data-target="#details-5027" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Blocked</span><span>(</span><span class="ident">message</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#LanguageModelError">LanguageModelError</a></span>
<div class="details collapse" id="details-5027">
<div class="comment"><p>The requestor is blocked from using this language model.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelError">LanguageModelError</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="LanguageModelError"></a><span class="code-item" id=5022>LanguageModelError</span> (cont. 1)

<a name="LanguageModelError.NoPermissions"></a><span class="ts" id=5024 data-target="#details-5024" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">NoPermissions</span><span>(</span><span class="ident">message</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#LanguageModelError">LanguageModelError</a></span>
<div class="details collapse" id="details-5024">
<div class="comment"><p>The requestor does not have permissions to use this
language model</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelError">LanguageModelError</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="LanguageModelError"></a><span class="code-item" id=5022>LanguageModelError</span> (cont. 2)

<a name="LanguageModelError.NotFound"></a><span class="ts" id=5030 data-target="#details-5030" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">NotFound</span><span>(</span><span class="ident">message</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#LanguageModelError">LanguageModelError</a></span>
<div class="details collapse" id="details-5030">
<div class="comment"><p>The language model does not exist.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelError">LanguageModelError</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Constructors
