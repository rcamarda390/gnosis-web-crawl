---
title: "VS Code API: <a name=\"CustomTextEditorProvider\"></a><span class=\"code-item\" id=2493>CustomTextEditorProvider</span> (con"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CustomTextEditorProvider\"></a><span class=\"code-item\" id=2493>CustomTextEditorProvider</span> (con."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-212.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-214.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CustomTextEditorProvider"></a><span class="code-item" id=2493>CustomTextEditorProvider</span> (con.

## <a name="CustomTextEditorProvider"></a><span class="code-item" id=2493>CustomTextEditorProvider</span> (cont. 1)

<a name="CustomTextEditorProvider.resolveCustomTextEditor"></a><span class="ts" id=2495 data-target="#details-2495" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resolveCustomTextEditor</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">webviewPanel</span><span>: </span><a class="type-ref" href="#WebviewPanel">WebviewPanel</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2495">
<div class="comment"><p>Resolve a custom editor for a given text resource.</p>
<p>This is called when a user first opens a resource for a <code>CustomTextEditorProvider</code>, or if they reopen an
existing editor using this <code>CustomTextEditorProvider</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>Document for the resource to resolve.</p>
</div></td></tr>
<tr><td><span class="ident">webviewPanel</span><span>: </span><a class="type-ref" href="#WebviewPanel">WebviewPanel</a></td><td><div class="comment"><p>The webview panel used to display the editor UI for this resource.</p>
<p>During resolve, the provider must fill in the initial html for the content webview panel and hook up all
the event listeners on it that it is interested in. The provider can also hold onto the <a href="#WebviewPanel">WebviewPanel</a> to
use later for example in a command. See <a href="#WebviewPanel">WebviewPanel</a> for additional details.</p>

## <a name="CustomTextEditorProvider"></a><span class="code-item" id=2493>CustomTextEditorProvider</span> (cont. 2)

</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token that indicates the result is no longer needed.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>Thenable indicating that the custom editor has been resolved.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="DataTransfer"></a><span class="code-item" id=2926>DataTransfer</span>

<div class="comment"><p>A map containing a mapping of the mime type of the corresponding transferred data.</p>
<p>Drag and drop controllers that implement <a href="#TreeDragAndDropController.handleDrag"><code>handleDrag</code></a> can add additional mime types to the
data transfer. These additional mime types will only be included in the <code>handleDrop</code> when the drag was initiated from
an element in the same drag and drop controller.</p>
</div>

#### Constructors

<a name="DataTransfer.DataTransfer"></a><span class="ts" id=2928 data-target="#details-2928" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DataTransfer</span><span>(</span><span>)</span><span>: </span><a class="type-ref" href="#DataTransfer">DataTransfer</a></span>
<div class="details collapse" id="details-2928">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#DataTransfer">DataTransfer</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Methods
