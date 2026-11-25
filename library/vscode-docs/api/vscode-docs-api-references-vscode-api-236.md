---
title: "VS Code API: <a name=\"DeclarationProvider\"></a><span class=\"code-item\" id=694>DeclarationProvider</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DeclarationProvider\"></a><span class=\"code-item\" id=694>DeclarationProvider</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-235.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-237.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DeclarationProvider"></a><span class="code-item" id=694>DeclarationProvider</span> (cont. 1).

## <a name="DeclarationProvider"></a><span class="code-item" id=694>DeclarationProvider</span> (cont. 1)

<a name="DeclarationProvider.provideDeclaration"></a><span class="ts" id=696 data-target="#details-696" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideDeclaration</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Declaration">Declaration</a>&gt;</span>
<div class="details collapse" id="details-696">
<div class="comment"><p>Provide the declaration of the symbol at the given position and document.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The position at which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Declaration">Declaration</a>&gt;</td><td><div class="comment"><p>A declaration or a thenable that resolves to such. The lack of a result can be

## <a name="DeclarationProvider"></a><span class="code-item" id=694>DeclarationProvider</span> (cont. 2)

signaled by returning <code>undefined</code> or <code>null</code>.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="DecorationInstanceRenderOptions"></a><span class="code-item" id=329>DecorationInstanceRenderOptions</span>

<div class="comment"><p>Represents render options for decoration instances. See <a href="#DecorationOptions.renderOptions">DecorationOptions.renderOptions</a>.</p>
</div>

#### Properties

<a name="DecorationInstanceRenderOptions.after"></a><span class="ts" id=333 data-target="#details-333" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">after</span><span>?</span><span>: </span><a class="type-ref" href="#ThemableDecorationAttachmentRenderOptions">ThemableDecorationAttachmentRenderOptions</a></span>
<div class="details collapse" id="details-333">
<div class="comment"><p>Defines the rendering options of the attachment that is inserted after the decorated text.</p>
</div>
</div>

<a name="DecorationInstanceRenderOptions.before"></a><span class="ts" id=332 data-target="#details-332" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">before</span><span>?</span><span>: </span><a class="type-ref" href="#ThemableDecorationAttachmentRenderOptions">ThemableDecorationAttachmentRenderOptions</a></span>
<div class="details collapse" id="details-332">
<div class="comment"><p>Defines the rendering options of the attachment that is inserted before the decorated text.</p>
</div>
</div>

<a name="DecorationInstanceRenderOptions.dark"></a><span class="ts" id=331 data-target="#details-331" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dark</span><span>?</span><span>: </span><a class="type-ref" href="#ThemableDecorationInstanceRenderOptions">ThemableDecorationInstanceRenderOptions</a></span>
<div class="details collapse" id="details-331">
<div class="comment"><p>Overwrite options for dark themes.</p>
</div>
</div>
