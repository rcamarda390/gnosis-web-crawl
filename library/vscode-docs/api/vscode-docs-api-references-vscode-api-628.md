---
title: "VS Code API: <a name=\"TextDocument\"></a><span class=\"code-item\" id=15>TextDocument</span> (cont. 6)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextDocument\"></a><span class=\"code-item\" id=15>TextDocument</span> (cont. 6)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-627.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-629.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 6).

## <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 6)

<tr><td><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>A range spanning a word, or <code>undefined</code>.</p>
</div></td></tr>
</table>
</div>
</div>

<a name="TextDocument.lineAt"></a><span class="ts" id=29 data-target="#details-29" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">lineAt</span><span>(</span><span class="ident">line</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#TextLine">TextLine</a></span>
<div class="details collapse" id="details-29">
<div class="comment"><p>Returns a text line denoted by the line number. Note
that the returned object is <em>not</em> live and changes to the
document are not reflected.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">line</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>A line number in <code>[0, lineCount)</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TextLine">TextLine</a></td><td><div class="comment"><p>A <a href="#TextLine">line</a>.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 7)

<a name="TextDocument.lineAt"></a><span class="ts" id=31 data-target="#details-31" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">lineAt</span><span>(</span><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a><span>)</span><span>: </span><a class="type-ref" href="#TextLine">TextLine</a></span>
<div class="details collapse" id="details-31">
<div class="comment"><p>Returns a text line denoted by the position. Note
that the returned object is <em>not</em> live and changes to the
document are not reflected.</p>
<p>The position will be <a href="#TextDocument.validatePosition">adjusted</a>.</p>
<p><em>See also</em>
<a href="#TextDocument.lineAt">TextDocument.lineAt</a></p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TextLine">TextLine</a></td><td><div class="comment"><p>A <a href="#TextLine">line</a>.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 8)

<a name="TextDocument.offsetAt"></a><span class="ts" id=34 data-target="#details-34" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">offsetAt</span><span>(</span><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a><span>)</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-34">
<div class="comment"><p>Converts the position to a zero-based offset.</p>
<p>The position will be <a href="#TextDocument.validatePosition">adjusted</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">number</span></td><td><div class="comment"><p>A valid zero-based offset in UTF-16 <a href="https://developer.mozilla.org/en-US/docs/Glossary/Code_unit">code units</a>.</p>
</div></td></tr>
</table>
</div>
</div>
