---
title: "VS Code API: window (cont. 20)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 20)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-77.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-79.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 20).

## window (cont. 20)

<a name="window.createTreeView"></a><span class="ts" id=2831 data-target="#details-2831" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createTreeView</span><span>&lt;</span>T<span>&gt;</span><span>(</span><span class="ident">viewId</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>: </span><a class="type-ref" href="#TreeViewOptions&amp;lt;T&amp;gt;">TreeViewOptions</a>&lt;<span class="type-ref">T</span>&gt;<span>)</span><span>: </span><a class="type-ref" href="#TreeView&amp;lt;T&amp;gt;">TreeView</a>&lt;<span class="type-ref">T</span>&gt;</span>
<div class="details collapse" id="details-2831">
<div class="comment"><p>Create a <a href="#TreeView">TreeView</a> for the view contributed using the extension point <code>views</code>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">viewId</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Id of the view contributed using the extension point <code>views</code>.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#TreeViewOptions&amp;lt;T&amp;gt;">TreeViewOptions</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>Options for creating the <a href="#TreeView">TreeView</a></p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TreeView&amp;lt;T&amp;gt;">TreeView</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>a <a href="#TreeView">TreeView</a>.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 21)

<a name="window.createWebviewPanel"></a><span class="ts" id=2772 data-target="#details-2772" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createWebviewPanel</span><span>(</span><span class="ident">viewType</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">title</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">showOptions</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a> &#124; {preserveFocus: <span class="type-intrinsic">boolean</span>, viewColumn: <a class="type-ref" href="#ViewColumn">ViewColumn</a>}, <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#WebviewPanelOptions">WebviewPanelOptions</a> &#38; <a class="type-ref" href="#WebviewOptions">WebviewOptions</a><span>)</span><span>: </span><a class="type-ref" href="#WebviewPanel">WebviewPanel</a></span>
<div class="details collapse" id="details-2772">
<div class="comment"><p>Create and show a new webview panel.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">viewType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Identifies the type of the webview panel.</p>
</div></td></tr>
<tr><td><span class="ident">title</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Title of the panel.</p>
</div></td></tr>
<tr><td><span class="ident">showOptions</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a> &#124; {preserveFocus: <span class="type-intrinsic">boolean</span>, viewColumn: <a class="type-ref" href="#ViewColumn">ViewColumn</a>}</td><td><div class="comment"><p>Where to show the webview in the editor. If preserveFocus is set, the new webview will not take focus.</p>
</div></td></tr>
