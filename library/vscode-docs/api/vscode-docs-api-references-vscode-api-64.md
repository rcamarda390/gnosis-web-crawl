---
title: "VS Code API: notebooks (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: notebooks (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-63.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-65.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: notebooks (cont. 3).

## notebooks (cont. 3)

<a name="notebooks.createRendererMessaging"></a><span class="ts" id=4006 data-target="#details-4006" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createRendererMessaging</span><span>(</span><span class="ident">rendererId</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#NotebookRendererMessaging">NotebookRendererMessaging</a></span>
<div class="details collapse" id="details-4006">
<div class="comment"><p>Creates a new messaging instance used to communicate with a specific renderer.</p>
<ul>
<li><em>Note 1:</em> Extensions can only create renderer that they have defined in their <code>package.json</code>-file</li>
<li><em>Note 2:</em> A renderer only has access to messaging if <code>requiresMessaging</code> is set to <code>always</code> or <code>optional</code> in
its <code>notebookRenderer</code> contribution.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">rendererId</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The renderer ID to communicate with</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#NotebookRendererMessaging">NotebookRendererMessaging</a></td><td><div class="comment"><p>A new notebook renderer messaging object.</p>
</div></td></tr>
</table>
</div>
</div>

## notebooks (cont. 4)

<a name="notebooks.registerNotebookCellStatusBarItemProvider"></a><span class="ts" id=4002 data-target="#details-4002" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerNotebookCellStatusBarItemProvider</span><span>(</span><span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#NotebookCellStatusBarItemProvider">NotebookCellStatusBarItemProvider</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-4002">
<div class="comment"><p>Register a <a href="#NotebookCellStatusBarItemProvider">cell statusbar item provider</a> for the given notebook type.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">notebookType</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The notebook type to register for.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#NotebookCellStatusBarItemProvider">NotebookCellStatusBarItemProvider</a></td><td><div class="comment"><p>A cell status bar provider.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>

## scm

<div class="comment"><p>Namespace for source control management.</p>
</div>

#### Variables

<a name="scm.inputBox"></a><span class="ts" id=4062 data-target="#details-4062" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">inputBox</span><span>: </span><a class="type-ref" href="#SourceControlInputBox">SourceControlInputBox</a></span>
<div class="details collapse" id="details-4062">
<div class="comment"><p>The <a href="#SourceControlInputBox">input box</a> for the last source control
created by the extension.</p>
<ul>
<li><em>deprecated</em> - Use SourceControl.inputBox instead</li>
</ul>
</div>
</div>

#### Functions
