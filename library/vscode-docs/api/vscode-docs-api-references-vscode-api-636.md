---
title: "VS Code API: <a name=\"TextEdit\"></a><span class=\"code-item\" id=892>TextEdit</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextEdit\"></a><span class=\"code-item\" id=892>TextEdit</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-635.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-637.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextEdit"></a><span class="code-item" id=892>TextEdit</span> (cont. 2).

## <a name="TextEdit"></a><span class="code-item" id=892>TextEdit</span> (cont. 2)

<a name="TextEdit.replace"></a><span class="ts" id=894 data-target="#details-894" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">replace</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">newText</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#TextEdit">TextEdit</a></span>
<div class="details collapse" id="details-894">
<div class="comment"><p>Utility to create a replace edit.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>A range.</p>
</div></td></tr>
<tr><td><span class="ident">newText</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A string.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TextEdit">TextEdit</a></td><td><div class="comment"><p>A new text edit object.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TextEdit"></a><span class="code-item" id=892>TextEdit</span> (cont. 3)

<a name="TextEdit.setEndOfLine"></a><span class="ts" id=905 data-target="#details-905" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">setEndOfLine</span><span>(</span><span class="ident">eol</span><span>: </span><a class="type-ref" href="#EndOfLine">EndOfLine</a><span>)</span><span>: </span><a class="type-ref" href="#TextEdit">TextEdit</a></span>
<div class="details collapse" id="details-905">
<div class="comment"><p>Utility to create an eol-edit.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">eol</span><span>: </span><a class="type-ref" href="#EndOfLine">EndOfLine</a></td><td><div class="comment"><p>An eol-sequence</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TextEdit">TextEdit</a></td><td><div class="comment"><p>A new text edit object.</p>
</div></td></tr>
</table>
</div>
</div>

#### Constructors
