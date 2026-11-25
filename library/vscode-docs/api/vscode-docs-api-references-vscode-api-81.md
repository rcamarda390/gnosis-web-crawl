---
title: "VS Code API: window (cont. 28)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 28)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-80.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-82.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 28).

## window (cont. 28)

<a name="window.registerTreeDataProvider"></a><span class="ts" id=2826 data-target="#details-2826" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerTreeDataProvider</span><span>&lt;</span>T<span>&gt;</span><span>(</span><span class="ident">viewId</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">treeDataProvider</span><span>: </span><a class="type-ref" href="#TreeDataProvider&amp;lt;T&amp;gt;">TreeDataProvider</a>&lt;<span class="type-ref">T</span>&gt;<span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-2826">
<div class="comment"><p>Register a <a href="#TreeDataProvider">TreeDataProvider</a> for the view contributed using the extension point <code>views</code>.
This will allow you to contribute data to the <a href="#TreeView">TreeView</a> and update if the data changes.</p>
<p><strong>Note:</strong> To get access to the <a href="#TreeView">TreeView</a> and perform operations on it, use <a href="#window.createTreeView">createTreeView</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">viewId</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Id of the view contributed using the extension point <code>views</code>.</p>
</div></td></tr>
<tr><td><span class="ident">treeDataProvider</span><span>: </span><a class="type-ref" href="#TreeDataProvider&amp;lt;T&amp;gt;">TreeDataProvider</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>A <a href="#TreeDataProvider">TreeDataProvider</a> that provides tree data for the view</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## window (cont. 29)

<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">disposable</a> that unregisters the <a href="#TreeDataProvider">TreeDataProvider</a>.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 30)

<a name="window.registerUriHandler"></a><span class="ts" id=2836 data-target="#details-2836" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerUriHandler</span><span>(</span><span class="ident">handler</span><span>: </span><a class="type-ref" href="#UriHandler">UriHandler</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-2836">
<div class="comment"><p>Registers a <a href="#UriHandler">uri handler</a> capable of handling system-wide <a href="#Uri">uris</a>.
In case there are multiple windows open, the topmost window will handle the uri.
A uri handler is scoped to the extension it is contributed from; it will only
be able to handle uris which are directed to the extension itself. A uri must respect
the following rules:</p>
<ul>
<li>The uri-scheme must be <code>vscode.env.uriScheme</code>;</li>
<li>The uri-authority must be the extension id (e.g. <code>my.extension</code>);</li>
<li>The uri-path, -query and -fragment parts are arbitrary.</li>
</ul>
<p>For example, if the <code>my.extension</code> extension registers a uri handler, it will only
be allowed to handle uris with the prefix <code>product-name://my.extension</code>.</p>
<p>An extension can only register a single uri handler in its entire activation lifetime.</p>
<ul>
<li><em>Note:</em> There is an activation event <code>onUri</code> that fires when a uri directed for
the current extension is about to be handled.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">handler</span><span>: </span><a class="type-ref" href="#UriHandler">UriHandler</a></td><td><div class="comment"><p>The uri handler to register for this extension.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
