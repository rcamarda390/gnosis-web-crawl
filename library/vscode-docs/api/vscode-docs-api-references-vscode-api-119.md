---
title: "VS Code API: workspace (cont. 44)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 44)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-118.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-120.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 44).

## workspace (cont. 44)

<a name="workspace.openTextDocument"></a><span class="ts" id=3428 data-target="#details-3428" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">openTextDocument</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">options</span><span>?</span><span>: </span>{encoding: <span class="type-intrinsic">string</span>}<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#TextDocument">TextDocument</a>&gt;</span>
<div class="details collapse" id="details-3428">
<div class="comment"><p>Opens a document. Will return early if this document is already open. Otherwise
the document is loaded and the <a href="#workspace.onDidOpenTextDocument">didOpen</a>-event fires.</p>
<p>The document is denoted by an <a href="#Uri">Uri</a>. Depending on the <a href="#Uri.scheme">scheme</a> the
following rules apply:</p>
<ul>
<li><code>file</code>-scheme: Open a file on disk (<code>openTextDocument(Uri.file(path))</code>). Will be rejected if the file
does not exist or cannot be loaded.</li>
<li><code>untitled</code>-scheme: Open a blank untitled file with associated path (<code>openTextDocument(Uri.file(path).with({ scheme: &#39;untitled&#39; }))</code>).
The language will be derived from the file name.</li>
<li>For all other schemes contributed <a href="#TextDocumentContentProvider">text document content providers</a> and
<a href="#FileSystemProvider">file system providers</a> are consulted.</li>
</ul>
<p><em>Note</em> that the lifecycle of the returned document is owned by the editor and not by the extension. That means an
<a href="#workspace.onDidCloseTextDocument">onDidClose</a>-event can occur at any time after opening it.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>

## workspace (cont. 45)

<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>Identifies the resource to open.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span>{encoding: <span class="type-intrinsic">string</span>}</td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#TextDocument">TextDocument</a>&gt;</td><td><div class="comment"><p>A promise that resolves to a <a href="#TextDocument">document</a>.</p>
</div></td></tr>
</table>
</div>
</div>
