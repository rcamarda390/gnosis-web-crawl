---
title: "VS Code API: window (cont. 31)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 31)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-81.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-83.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 31).

## window (cont. 31)

<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">disposable</a> that unregisters the handler.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 32)

<a name="window.registerWebviewPanelSerializer"></a><span class="ts" id=2839 data-target="#details-2839" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerWebviewPanelSerializer</span><span>(</span><span class="ident">viewType</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">serializer</span><span>: </span><a class="type-ref" href="#WebviewPanelSerializer&amp;lt;T&amp;gt;">WebviewPanelSerializer</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-2839">
<div class="comment"><p>Registers a webview panel serializer.</p>
<p>Extensions that support reviving should have an <code>&quot;onWebviewPanel:viewType&quot;</code> activation event and
make sure that <code>registerWebviewPanelSerializer</code> is called during activation.</p>
<p>Only a single serializer may be registered at a time for a given <code>viewType</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">viewType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Type of the webview panel that can be serialized.</p>
</div></td></tr>
<tr><td><span class="ident">serializer</span><span>: </span><a class="type-ref" href="#WebviewPanelSerializer&amp;lt;T&amp;gt;">WebviewPanelSerializer</a></td><td><div class="comment"><p>Webview serializer.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">disposable</a> that unregisters the serializer.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 33)

<a name="window.registerWebviewViewProvider"></a><span class="ts" id=2843 data-target="#details-2843" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerWebviewViewProvider</span><span>(</span><span class="ident">viewId</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#WebviewViewProvider">WebviewViewProvider</a>, <span class="ident">options</span><span>?</span><span>: </span>{webviewOptions: {retainContextWhenHidden: <span class="type-intrinsic">boolean</span>}}<span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-2843">
<div class="comment"><p>Register a new provider for webview views.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">viewId</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Unique id of the view. This should match the <code>id</code> from the
  <code>views</code> contribution in the package.json.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#WebviewViewProvider">WebviewViewProvider</a></td><td><div class="comment"><p>Provider for the webview views.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span>{webviewOptions: {retainContextWhenHidden: <span class="type-intrinsic">boolean</span>}}</td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>Disposable that unregisters the provider.</p>
</div></td></tr>
</table>
</div>
</div>
