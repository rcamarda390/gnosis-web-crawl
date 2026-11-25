---
title: "VS Code API: <a name=\"TextEditor\"></a><span class=\"code-item\" id=334>TextEditor</span> (cont. 6)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextEditor\"></a><span class=\"code-item\" id=334>TextEditor</span> (cont. 6)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-640.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-642.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextEditor"></a><span class="code-item" id=334>TextEditor</span> (cont. 6).

## <a name="TextEditor"></a><span class="code-item" id=334>TextEditor</span> (cont. 6)

<a name="TextEditor.revealRange"></a><span class="ts" id=365 data-target="#details-365" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">revealRange</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">revealType</span><span>?</span><span>: </span><a class="type-ref" href="#TextEditorRevealType">TextEditorRevealType</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-365">
<div class="comment"><p>Scroll as indicated by <code>revealType</code> in order to reveal the given range.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>A range.</p>
</div></td></tr>
<tr><td><span class="ident">revealType</span><span>?</span><span>: </span><a class="type-ref" href="#TextEditorRevealType">TextEditorRevealType</a></td><td><div class="comment"><p>The scrolling strategy for revealing <code>range</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TextEditor"></a><span class="code-item" id=334>TextEditor</span> (cont. 7)

<a name="TextEditor.setDecorations"></a><span class="ts" id=361 data-target="#details-361" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">setDecorations</span><span>(</span><span class="ident">decorationType</span><span>: </span><a class="type-ref" href="#TextEditorDecorationType">TextEditorDecorationType</a>, <span class="ident">rangesOrOptions</span><span>: </span>readonly <a class="type-ref" href="#Range">Range</a>[] &#124; readonly <a class="type-ref" href="#DecorationOptions">DecorationOptions</a>[]<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-361">
<div class="comment"><p>Adds a set of decorations to the text editor. If a set of decorations already exists with
the given <a href="#TextEditorDecorationType">decoration type</a>, they will be replaced. If
<code>rangesOrOptions</code> is empty, the existing decorations with the given <a href="#TextEditorDecorationType">decoration type</a>
will be removed.</p>
<p><em>See also</em>
<a href="#window.createTextEditorDecorationType">createTextEditorDecorationType</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">decorationType</span><span>: </span><a class="type-ref" href="#TextEditorDecorationType">TextEditorDecorationType</a></td><td><div class="comment"><p>A decoration type.</p>
</div></td></tr>
<tr><td><span class="ident">rangesOrOptions</span><span>: </span>readonly <a class="type-ref" href="#Range">Range</a>[] &#124; readonly <a class="type-ref" href="#DecorationOptions">DecorationOptions</a>[]</td><td><div class="comment"><p>Either <a href="#Range">ranges</a> or more detailed <a href="#DecorationOptions">options</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
