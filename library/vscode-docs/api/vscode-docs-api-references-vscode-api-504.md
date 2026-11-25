---
title: "VS Code API: <a name=\"Selection\"></a><span class=\"code-item\" id=130>Selection</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Selection\"></a><span class=\"code-item\" id=130>Selection</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-503.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-505.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Selection"></a><span class="code-item" id=130>Selection</span> (cont. 2).

## <a name="Selection"></a><span class="code-item" id=130>Selection</span> (cont. 2)

<a name="Selection.active"></a><span class="ts" id=141 data-target="#details-141" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">active</span><span>: </span><a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-141">
<div class="comment"><p>The position of the cursor.
This position might be before or after <a href="#Selection.anchor">anchor</a>.</p>
</div>
</div>

<a name="Selection.anchor"></a><span class="ts" id=140 data-target="#details-140" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">anchor</span><span>: </span><a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-140">
<div class="comment"><p>The position at which the selection starts.
This position might be before or after <a href="#Selection.active">active</a>.</p>
</div>
</div>

<a name="Selection.end"></a><span class="ts" id=144 data-target="#details-144" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">end</span><span>: </span><a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-144">
<div class="comment"><p>The end position. It is after or equal to <a href="#Range.start">start</a>.</p>
</div>
</div>

<a name="Selection.isEmpty"></a><span class="ts" id=145 data-target="#details-145" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isEmpty</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-145">
<div class="comment"><p><code>true</code> if <code>start</code> and <code>end</code> are equal.</p>
</div>
</div>

## <a name="Selection"></a><span class="code-item" id=130>Selection</span> (cont. 3)

<a name="Selection.isReversed"></a><span class="ts" id=142 data-target="#details-142" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isReversed</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-142">
<div class="comment"><p>A selection is reversed if its <a href="#Selection.anchor">anchor</a> is the <a href="#Range.end">end</a> position.</p>
</div>
</div>

<a name="Selection.isSingleLine"></a><span class="ts" id=146 data-target="#details-146" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isSingleLine</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-146">
<div class="comment"><p><code>true</code> if <code>start.line</code> and <code>end.line</code> are equal.</p>
</div>
</div>

<a name="Selection.start"></a><span class="ts" id=143 data-target="#details-143" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">start</span><span>: </span><a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-143">
<div class="comment"><p>The start position. It is before or equal to <a href="#Range.end">end</a>.</p>
</div>
</div>

#### Methods
