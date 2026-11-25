---
title: "VS Code API: <a name=\"DecorationRangeBehavior\"></a><span class=\"code-item\" id=217>DecorationRangeBehavior</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DecorationRangeBehavior\"></a><span class=\"code-item\" id=217>DecorationRangeBehavior</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-237.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-239.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DecorationRangeBehavior"></a><span class="code-item" id=217>DecorationRangeBehavior</span>.

## <a name="DecorationRangeBehavior"></a><span class="code-item" id=217>DecorationRangeBehavior</span>

<div class="comment"><p>Describes the behavior of decorations when typing/editing at their edges.</p>
</div>

#### Enumeration Members

<a name="DecorationRangeBehavior.OpenOpen"></a><span class="ts" id=218 data-target="#details-218" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">OpenOpen</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-218">
<div class="comment"><p>The decoration&#39;s range will widen when edits occur at the start or end.</p>
</div>
</div>

<a name="DecorationRangeBehavior.ClosedClosed"></a><span class="ts" id=219 data-target="#details-219" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ClosedClosed</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-219">
<div class="comment"><p>The decoration&#39;s range will not widen when edits occur at the start or end.</p>
</div>
</div>

<a name="DecorationRangeBehavior.OpenClosed"></a><span class="ts" id=220 data-target="#details-220" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">OpenClosed</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-220">
<div class="comment"><p>The decoration&#39;s range will widen when edits occur at the start, but not at the end.</p>
</div>
</div>

<a name="DecorationRangeBehavior.ClosedOpen"></a><span class="ts" id=221 data-target="#details-221" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ClosedOpen</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-221">
<div class="comment"><p>The decoration&#39;s range will widen when edits occur at the end, but not at the start.</p>
</div>
</div>

## <a name="DecorationRenderOptions"></a><span class="code-item" id=293>DecorationRenderOptions</span>

<div class="comment"><p>Represents rendering styles for a <a href="#TextEditorDecorationType">text editor decoration</a>.</p>
</div>

#### Properties

<a name="DecorationRenderOptions.after"></a><span class="ts" id=321 data-target="#details-321" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">after</span><span>?</span><span>: </span><a class="type-ref" href="#ThemableDecorationAttachmentRenderOptions">ThemableDecorationAttachmentRenderOptions</a></span>
<div class="details collapse" id="details-321">
<div class="comment"><p>Defines the rendering options of the attachment that is inserted after the decorated text.</p>
</div>
</div>

<a name="DecorationRenderOptions.backgroundColor"></a><span class="ts" id=299 data-target="#details-299" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">backgroundColor</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#ThemeColor">ThemeColor</a></span>
<div class="details collapse" id="details-299">
<div class="comment"><p>Background color of the decoration. Use rgba() and define transparent background colors to play well with other decorations.
Alternatively a color from the color registry can be <a href="#ThemeColor">referenced</a>.</p>
</div>
</div>

<a name="DecorationRenderOptions.before"></a><span class="ts" id=320 data-target="#details-320" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">before</span><span>?</span><span>: </span><a class="type-ref" href="#ThemableDecorationAttachmentRenderOptions">ThemableDecorationAttachmentRenderOptions</a></span>
<div class="details collapse" id="details-320">
<div class="comment"><p>Defines the rendering options of the attachment that is inserted before the decorated text.</p>
</div>
</div>
