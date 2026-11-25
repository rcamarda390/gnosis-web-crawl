---
title: "VS Code API: <a name=\"CustomReadonlyEditorProvider\"></a><span class=\"code-item\" id=2523>CustomReadonlyEditorProvider&lt;"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CustomReadonlyEditorProvider\"></a><span class=\"code-item\" id=2523>CustomReadonlyEditorProvider&lt;."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-211.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-213.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CustomReadonlyEditorProvider"></a><span class="code-item" id=2523>CustomReadonlyEditorProvider&lt;.

## <a name="CustomReadonlyEditorProvider"></a><span class="code-item" id=2523>CustomReadonlyEditorProvider&lt;T&gt;</span> (cont. 3)

<a name="CustomReadonlyEditorProvider.resolveCustomEditor"></a><span class="ts" id=2531 data-target="#details-2531" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resolveCustomEditor</span><span>(</span><span class="ident">document</span><span>: </span><span class="type-ref">T</span>, <span class="ident">webviewPanel</span><span>: </span><a class="type-ref" href="#WebviewPanel">WebviewPanel</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2531">
<div class="comment"><p>Resolve a custom editor for a given resource.</p>
<p>This is called whenever the user opens a new editor for this <code>CustomEditorProvider</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>Document for the resource being resolved.</p>
</div></td></tr>
<tr><td><span class="ident">webviewPanel</span><span>: </span><a class="type-ref" href="#WebviewPanel">WebviewPanel</a></td><td><div class="comment"><p>The webview panel used to display the editor UI for this resource.</p>
<p>During resolve, the provider must fill in the initial html for the content webview panel and hook up all
the event listeners on it that it is interested in. The provider can also hold onto the <code>WebviewPanel</code> to
use later for example in a command. See <a href="#WebviewPanel">WebviewPanel</a> for additional details.</p>
</div></td></tr>

## <a name="CustomReadonlyEditorProvider"></a><span class="code-item" id=2523>CustomReadonlyEditorProvider&lt;T&gt;</span> (cont. 4)

<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token that indicates the result is no longer needed.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>Optional thenable indicating that the custom editor has been resolved.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="CustomTextEditorProvider"></a><span class="code-item" id=2493>CustomTextEditorProvider</span>

<div class="comment"><p>Provider for text based custom editors.</p>
<p>Text based custom editors use a <a href="#TextDocument">TextDocument</a> as their data model. This considerably simplifies
implementing a custom editor as it allows the editor to handle many common operations such as
undo and backup. The provider is responsible for synchronizing text changes between the webview and the <a href="#TextDocument">TextDocument</a>.</p>
</div>

#### Methods
