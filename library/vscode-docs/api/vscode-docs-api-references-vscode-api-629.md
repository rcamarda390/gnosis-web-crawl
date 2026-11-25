---
title: "VS Code API: <a name=\"TextDocument\"></a><span class=\"code-item\" id=15>TextDocument</span> (cont. 9)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextDocument\"></a><span class=\"code-item\" id=15>TextDocument</span> (cont. 9)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-628.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-630.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 9).

## <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 9)

<a name="TextDocument.positionAt"></a><span class="ts" id=37 data-target="#details-37" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">positionAt</span><span>(</span><span class="ident">offset</span><span>: </span><span class="type-intrinsic">number</span><span>)</span><span>: </span><a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-37">
<div class="comment"><p>Converts a zero-based offset to a position.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">offset</span><span>: </span><span class="type-intrinsic">number</span></td><td><div class="comment"><p>A zero-based offset into the document. This offset is in UTF-16 <a href="https://developer.mozilla.org/en-US/docs/Glossary/Code_unit">code units</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A valid <a href="#Position">Position</a>.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 10)

<a name="TextDocument.save"></a><span class="ts" id=25 data-target="#details-25" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">save</span><span>(</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</span>
<div class="details collapse" id="details-25">
<div class="comment"><p>Save the underlying file.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</td><td><div class="comment"><p>A promise that will resolve to <code>true</code> when the file
has been saved. If the save failed, will return <code>false</code>.</p>
</div></td></tr>
</table>
</div>
</div>

<a name="TextDocument.validatePosition"></a><span class="ts" id=50 data-target="#details-50" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">validatePosition</span><span>(</span><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a><span>)</span><span>: </span><a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-50">
<div class="comment"><p>Ensure a position is contained in the range of this document.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The given position or a new, adjusted position.</p>
</div></td></tr>
</table>
</div>
</div>
