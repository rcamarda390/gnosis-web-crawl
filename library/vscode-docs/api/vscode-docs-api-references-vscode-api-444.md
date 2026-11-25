---
title: "VS Code API: <a name=\"NotebookEditor\"></a><span class=\"code-item\" id=3721>NotebookEditor</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"NotebookEditor\"></a><span class=\"code-item\" id=3721>NotebookEditor</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-443.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-445.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="NotebookEditor"></a><span class="code-item" id=3721>NotebookEditor</span> (cont. 2).

## <a name="NotebookEditor"></a><span class="code-item" id=3721>NotebookEditor</span> (cont. 2)

<a name="NotebookEditor.revealRange"></a><span class="ts" id=3728 data-target="#details-3728" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">revealRange</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#NotebookRange">NotebookRange</a>, <span class="ident">revealType</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookEditorRevealType">NotebookEditorRevealType</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-3728">
<div class="comment"><p>Scroll as indicated by <code>revealType</code> in order to reveal the given range.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#NotebookRange">NotebookRange</a></td><td><div class="comment"><p>A range.</p>
</div></td></tr>
<tr><td><span class="ident">revealType</span><span>?</span><span>: </span><a class="type-ref" href="#NotebookEditorRevealType">NotebookEditorRevealType</a></td><td><div class="comment"><p>The scrolling strategy for revealing <code>range</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="NotebookEditorRevealType"></a><span class="code-item" id=3716>NotebookEditorRevealType</span>

<div class="comment"><p>Represents a notebook editor that is attached to a <a href="#NotebookDocument">notebook</a>.</p>
</div>

#### Enumeration Members

<a name="NotebookEditorRevealType.Default"></a><span class="ts" id=3717 data-target="#details-3717" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Default</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-3717">
<div class="comment"><p>The range will be revealed with as little scrolling as possible.</p>
</div>
</div>

<a name="NotebookEditorRevealType.InCenter"></a><span class="ts" id=3718 data-target="#details-3718" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">InCenter</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-3718">
<div class="comment"><p>The range will always be revealed in the center of the viewport.</p>
</div>
</div>

<a name="NotebookEditorRevealType.InCenterIfOutsideViewport"></a><span class="ts" id=3719 data-target="#details-3719" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">InCenterIfOutsideViewport</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-3719">
<div class="comment"><p>If the range is outside the viewport, it will be revealed in the center of the viewport.
Otherwise, it will be revealed with as little scrolling as possible.</p>
</div>
</div>

<a name="NotebookEditorRevealType.AtTop"></a><span class="ts" id=3720 data-target="#details-3720" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">AtTop</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-3720">
<div class="comment"><p>The range will always be revealed at the top of the viewport.</p>
</div>
</div>
