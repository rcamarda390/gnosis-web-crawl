---
title: "VS Code API: <a name=\"ThemableDecorationAttachmentRenderOptions\"></a><span class=\"code-item\" id=280>ThemableDecorationAt"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ThemableDecorationAttachmentRenderOptions\"></a><span class=\"code-item\" id=280>ThemableDecorationAt."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-650.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-652.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ThemableDecorationAttachmentRenderOptions"></a><span class="code-item" id=280>ThemableDecorationAt.

## <a name="ThemableDecorationAttachmentRenderOptions"></a><span class="code-item" id=280>ThemableDecorationAttachmentRenderOptions</span>

<div class="comment"><p>Represents theme specific rendering styles for <a href="#ThemableDecorationRenderOptions.before">before</a> and
<a href="#ThemableDecorationRenderOptions.after">after</a> the content of text decorations.</p>
</div>

#### Properties

<a name="ThemableDecorationAttachmentRenderOptions.backgroundColor"></a><span class="ts" id=289 data-target="#details-289" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">backgroundColor</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#ThemeColor">ThemeColor</a></span>
<div class="details collapse" id="details-289">
<div class="comment"><p>CSS styling property that will be applied to the decoration attachment.</p>
</div>
</div>

<a name="ThemableDecorationAttachmentRenderOptions.border"></a><span class="ts" id=283 data-target="#details-283" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">border</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-283">
<div class="comment"><p>CSS styling property that will be applied to the decoration attachment.</p>
</div>
</div>

<a name="ThemableDecorationAttachmentRenderOptions.borderColor"></a><span class="ts" id=284 data-target="#details-284" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">borderColor</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#ThemeColor">ThemeColor</a></span>
<div class="details collapse" id="details-284">
<div class="comment"><p>CSS styling property that will be applied to text enclosed by a decoration.</p>
</div>
</div>

## <a name="ThemableDecorationAttachmentRenderOptions"></a><span class="code-item" id=280>ThemableDecorationAttachmentRenderOptions</span> (cont. 1)

<a name="ThemableDecorationAttachmentRenderOptions.color"></a><span class="ts" id=288 data-target="#details-288" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">color</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#ThemeColor">ThemeColor</a></span>
<div class="details collapse" id="details-288">
<div class="comment"><p>CSS styling property that will be applied to the decoration attachment.</p>
</div>
</div>

<a name="ThemableDecorationAttachmentRenderOptions.contentIconPath"></a><span class="ts" id=282 data-target="#details-282" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">contentIconPath</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-282">
<div class="comment"><p>An <strong>absolute path</strong> or an URI to an image to be rendered in the attachment. Either an icon
or a text can be shown, but not both.</p>
</div>
</div>

<a name="ThemableDecorationAttachmentRenderOptions.contentText"></a><span class="ts" id=281 data-target="#details-281" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">contentText</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-281">
<div class="comment"><p>Defines a text content that is shown in the attachment. Either an icon or a text can be shown, but not both.</p>
</div>
</div>
