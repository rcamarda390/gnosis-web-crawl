---
title: "VS Code API: <a name=\"SnippetTextEdit\"></a><span class=\"code-item\" id=914>SnippetTextEdit</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SnippetTextEdit\"></a><span class=\"code-item\" id=914>SnippetTextEdit</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-525.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-527.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SnippetTextEdit"></a><span class="code-item" id=914>SnippetTextEdit</span> (cont. 1).

## <a name="SnippetTextEdit"></a><span class="code-item" id=914>SnippetTextEdit</span> (cont. 1)

<a name="SnippetTextEdit.replace"></a><span class="ts" id=916 data-target="#details-916" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">replace</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">snippet</span><span>: </span><a class="type-ref" href="#SnippetString">SnippetString</a><span>)</span><span>: </span><a class="type-ref" href="#SnippetTextEdit">SnippetTextEdit</a></span>
<div class="details collapse" id="details-916">
<div class="comment"><p>Utility to create a replace snippet edit.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>A range.</p>
</div></td></tr>
<tr><td><span class="ident">snippet</span><span>: </span><a class="type-ref" href="#SnippetString">SnippetString</a></td><td><div class="comment"><p>A snippet string.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SnippetTextEdit">SnippetTextEdit</a></td><td><div class="comment"><p>A new snippet edit object.</p>
</div></td></tr>
</table>
</div>
</div>

#### Constructors

## <a name="SnippetTextEdit"></a><span class="code-item" id=914>SnippetTextEdit</span> (cont. 2)

<a name="SnippetTextEdit.SnippetTextEdit"></a><span class="ts" id=924 data-target="#details-924" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SnippetTextEdit</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">snippet</span><span>: </span><a class="type-ref" href="#SnippetString">SnippetString</a><span>)</span><span>: </span><a class="type-ref" href="#SnippetTextEdit">SnippetTextEdit</a></span>
<div class="details collapse" id="details-924">
<div class="comment"><p>Create a new snippet edit.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>A range.</p>
</div></td></tr>
<tr><td><span class="ident">snippet</span><span>: </span><a class="type-ref" href="#SnippetString">SnippetString</a></td><td><div class="comment"><p>A snippet string.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SnippetTextEdit">SnippetTextEdit</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="SnippetTextEdit.keepWhitespace"></a><span class="ts" id=929 data-target="#details-929" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">keepWhitespace</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-929">
<div class="comment"><p>Whether the snippet edit should be applied with existing whitespace preserved.</p>
</div>
</div>
