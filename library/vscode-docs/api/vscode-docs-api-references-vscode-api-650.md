---
title: "VS Code API: <a name=\"TextLine\"></a><span class=\"code-item\" id=8>TextLine</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextLine\"></a><span class=\"code-item\" id=8>TextLine</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-649.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-651.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextLine"></a><span class="code-item" id=8>TextLine</span>.

## <a name="TextLine"></a><span class="code-item" id=8>TextLine</span>

<div class="comment"><p>Represents a line of text, such as a line of source code.</p>
<p>TextLine objects are <strong>immutable</strong>. When a <a href="#TextDocument">document</a> changes,
previously retrieved lines will not represent the latest state.</p>
</div>

#### Properties

<a name="TextLine.firstNonWhitespaceCharacterIndex"></a><span class="ts" id=13 data-target="#details-13" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">firstNonWhitespaceCharacterIndex</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-13">
<div class="comment"><p>The offset of the first character which is not a whitespace character as defined
by <code>/\s/</code>. <strong>Note</strong> that if a line is all whitespace the length of the line is returned.</p>
</div>
</div>

<a name="TextLine.isEmptyOrWhitespace"></a><span class="ts" id=14 data-target="#details-14" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isEmptyOrWhitespace</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-14">
<div class="comment"><p>Whether this line is whitespace only, shorthand
for <a href="#TextLine.firstNonWhitespaceCharacterIndex">TextLine.firstNonWhitespaceCharacterIndex</a> === <a href="#TextLine.text">TextLine.text.length</a>.</p>
</div>
</div>

<a name="TextLine.lineNumber"></a><span class="ts" id=9 data-target="#details-9" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">lineNumber</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-9">
<div class="comment"><p>The zero-based line number.</p>
</div>
</div>

## <a name="TextLine"></a><span class="code-item" id=8>TextLine</span> (cont. 1)

<a name="TextLine.range"></a><span class="ts" id=11 data-target="#details-11" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-11">
<div class="comment"><p>The range this line covers without the line separator characters.</p>
</div>
</div>

<a name="TextLine.rangeIncludingLineBreak"></a><span class="ts" id=12 data-target="#details-12" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">rangeIncludingLineBreak</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-12">
<div class="comment"><p>The range this line covers with the line separator characters.</p>
</div>
</div>

<a name="TextLine.text"></a><span class="ts" id=10 data-target="#details-10" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-10">
<div class="comment"><p>The text of this line without the line separator characters.</p>
</div>
</div>
