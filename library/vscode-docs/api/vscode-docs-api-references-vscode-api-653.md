---
title: "VS Code API: <a name=\"ThemableDecorationInstanceRenderOptions\"></a><span class=\"code-item\" id=326>ThemableDecorationInst"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ThemableDecorationInstanceRenderOptions\"></a><span class=\"code-item\" id=326>ThemableDecorationInst."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-652.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-654.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ThemableDecorationInstanceRenderOptions"></a><span class="code-item" id=326>ThemableDecorationInst.

## <a name="ThemableDecorationInstanceRenderOptions"></a><span class="code-item" id=326>ThemableDecorationInstanceRenderOptions</span>

<div class="comment"><p>Represents themable render options for decoration instances.</p>
</div>

#### Properties

<a name="ThemableDecorationInstanceRenderOptions.after"></a><span class="ts" id=328 data-target="#details-328" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">after</span><span>?</span><span>: </span><a class="type-ref" href="#ThemableDecorationAttachmentRenderOptions">ThemableDecorationAttachmentRenderOptions</a></span>
<div class="details collapse" id="details-328">
<div class="comment"><p>Defines the rendering options of the attachment that is inserted after the decorated text.</p>
</div>
</div>

<a name="ThemableDecorationInstanceRenderOptions.before"></a><span class="ts" id=327 data-target="#details-327" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">before</span><span>?</span><span>: </span><a class="type-ref" href="#ThemableDecorationAttachmentRenderOptions">ThemableDecorationAttachmentRenderOptions</a></span>
<div class="details collapse" id="details-327">
<div class="comment"><p>Defines the rendering options of the attachment that is inserted before the decorated text.</p>
</div>
</div>

## <a name="ThemableDecorationRenderOptions"></a><span class="code-item" id=256>ThemableDecorationRenderOptions</span>

<div class="comment"><p>Represents theme specific rendering styles for a <a href="#TextEditorDecorationType">text editor decoration</a>.</p>
</div>

#### Properties

<a name="ThemableDecorationRenderOptions.after"></a><span class="ts" id=279 data-target="#details-279" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">after</span><span>?</span><span>: </span><a class="type-ref" href="#ThemableDecorationAttachmentRenderOptions">ThemableDecorationAttachmentRenderOptions</a></span>
<div class="details collapse" id="details-279">
<div class="comment"><p>Defines the rendering options of the attachment that is inserted after the decorated text.</p>
</div>
</div>

<a name="ThemableDecorationRenderOptions.backgroundColor"></a><span class="ts" id=257 data-target="#details-257" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">backgroundColor</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#ThemeColor">ThemeColor</a></span>
<div class="details collapse" id="details-257">
<div class="comment"><p>Background color of the decoration. Use rgba() and define transparent background colors to play well with other decorations.
Alternatively a color from the color registry can be <a href="#ThemeColor">referenced</a>.</p>
</div>
</div>

<a name="ThemableDecorationRenderOptions.before"></a><span class="ts" id=278 data-target="#details-278" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">before</span><span>?</span><span>: </span><a class="type-ref" href="#ThemableDecorationAttachmentRenderOptions">ThemableDecorationAttachmentRenderOptions</a></span>
<div class="details collapse" id="details-278">
<div class="comment"><p>Defines the rendering options of the attachment that is inserted before the decorated text.</p>
</div>
</div>
