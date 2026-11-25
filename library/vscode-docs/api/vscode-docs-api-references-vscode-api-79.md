---
title: "VS Code API: window (cont. 22)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 22)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-78.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-80.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 22).

## window (cont. 22)

<tr><td><span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#WebviewPanelOptions">WebviewPanelOptions</a> &#38; <a class="type-ref" href="#WebviewOptions">WebviewOptions</a></td><td><div class="comment"><p>Settings for the new panel.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#WebviewPanel">WebviewPanel</a></td><td><div class="comment"><p>New webview panel.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 23)

<a name="window.registerCustomEditorProvider"></a><span class="ts" id=2852 data-target="#details-2852" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerCustomEditorProvider</span><span>(</span><span class="ident">viewType</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#CustomTextEditorProvider">CustomTextEditorProvider</a> &#124; <a class="type-ref" href="#CustomReadonlyEditorProvider&amp;lt;T&amp;gt;">CustomReadonlyEditorProvider</a>&lt;<a class="type-ref" href="#CustomDocument">CustomDocument</a>&gt; &#124; <a class="type-ref" href="#CustomEditorProvider&amp;lt;T&amp;gt;">CustomEditorProvider</a>&lt;<a class="type-ref" href="#CustomDocument">CustomDocument</a>&gt;, <span class="ident">options</span><span>?</span><span>: </span>{supportsMultipleEditorsPerDocument: <span class="type-intrinsic">boolean</span>, webviewOptions: <a class="type-ref" href="#WebviewPanelOptions">WebviewPanelOptions</a>}<span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-2852">
<div class="comment"><p>Register a provider for custom editors for the <code>viewType</code> contributed by the <code>customEditors</code> extension point.</p>
<p>When a custom editor is opened, an <code>onCustomEditor:viewType</code> activation event is fired. Your extension
must register a <a href="#CustomTextEditorProvider">CustomTextEditorProvider</a>, <a href="#CustomReadonlyEditorProvider">CustomReadonlyEditorProvider</a>,
<a href="#CustomEditorProvider">CustomEditorProvider</a>for <code>viewType</code> as part of activation.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>

## window (cont. 24)

<tr><td><span class="ident">viewType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Unique identifier for the custom editor provider. This should match the <code>viewType</code> from the
  <code>customEditors</code> contribution point.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#CustomTextEditorProvider">CustomTextEditorProvider</a> &#124; <a class="type-ref" href="#CustomReadonlyEditorProvider&amp;lt;T&amp;gt;">CustomReadonlyEditorProvider</a>&lt;<a class="type-ref" href="#CustomDocument">CustomDocument</a>&gt; &#124; <a class="type-ref" href="#CustomEditorProvider&amp;lt;T&amp;gt;">CustomEditorProvider</a>&lt;<a class="type-ref" href="#CustomDocument">CustomDocument</a>&gt;</td><td><div class="comment"><p>Provider that resolves custom editors.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span>{supportsMultipleEditorsPerDocument: <span class="type-intrinsic">boolean</span>, webviewOptions: <a class="type-ref" href="#WebviewPanelOptions">WebviewPanelOptions</a>}</td><td><div class="comment"><p>Options for the provider.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>Disposable that unregisters the provider.</p>
</div></td></tr>
</table>
</div>
</div>
