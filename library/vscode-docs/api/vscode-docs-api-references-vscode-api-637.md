---
title: "VS Code API: <a name=\"TextEdit\"></a><span class=\"code-item\" id=892>TextEdit</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextEdit\"></a><span class=\"code-item\" id=892>TextEdit</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-636.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-638.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextEdit"></a><span class="code-item" id=892>TextEdit</span> (cont. 4).

## <a name="TextEdit"></a><span class="code-item" id=892>TextEdit</span> (cont. 4)

<a name="TextEdit.TextEdit"></a><span class="ts" id=908 data-target="#details-908" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TextEdit</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">newText</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#TextEdit">TextEdit</a></span>
<div class="details collapse" id="details-908">
<div class="comment"><p>Create a new TextEdit.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>A range.</p>
</div></td></tr>
<tr><td><span class="ident">newText</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A string.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TextEdit">TextEdit</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="TextEdit.newEol"></a><span class="ts" id=913 data-target="#details-913" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">newEol</span><span>?</span><span>: </span><a class="type-ref" href="#EndOfLine">EndOfLine</a></span>
<div class="details collapse" id="details-913">
<div class="comment"><p>The eol-sequence used in the document.</p>
<p><em>Note</em> that the eol-sequence will be applied to the
whole document.</p>
</div>
</div>

## <a name="TextEdit"></a><span class="code-item" id=892>TextEdit</span> (cont. 5)

<a name="TextEdit.newText"></a><span class="ts" id=912 data-target="#details-912" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">newText</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-912">
<div class="comment"><p>The string this edit will insert.</p>
</div>
</div>

<a name="TextEdit.range"></a><span class="ts" id=911 data-target="#details-911" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-911">
<div class="comment"><p>The range this edit applies to.</p>
</div>
</div>
