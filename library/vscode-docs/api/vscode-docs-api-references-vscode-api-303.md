---
title: "VS Code API: <a name=\"FileDecorationProvider\"></a><span class=\"code-item\" id=2037>FileDecorationProvider</span> (cont. 1"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileDecorationProvider\"></a><span class=\"code-item\" id=2037>FileDecorationProvider</span> (cont. 1."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-302.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-304.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileDecorationProvider"></a><span class="code-item" id=2037>FileDecorationProvider</span> (cont. 1.

## <a name="FileDecorationProvider"></a><span class="code-item" id=2037>FileDecorationProvider</span> (cont. 1)

<a name="FileDecorationProvider.provideFileDecoration"></a><span class="ts" id=2040 data-target="#details-2040" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideFileDecoration</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#FileDecoration">FileDecoration</a>&gt;</span>
<div class="details collapse" id="details-2040">
<div class="comment"><p>Provide decorations for a given uri.</p>
<p><em>Note</em> that this function is only called when a file gets rendered in the UI.
This means a decoration from a descendent that propagates upwards must be signaled
to the editor via the <a href="#FileDecorationProvider.onDidChangeFileDecorations">onDidChangeFileDecorations</a>-event.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the file to provide a decoration for.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#FileDecoration">FileDecoration</a>&gt;</td><td><div class="comment"><p>A decoration or a thenable that resolves to such.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="FileDeleteEvent"></a><span class="code-item" id=3320>FileDeleteEvent</span>

<div class="comment"><p>An event that is fired after files are deleted.</p>
</div>

#### Properties

<a name="FileDeleteEvent.files"></a><span class="ts" id=3321 data-target="#details-3321" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">files</span><span>: </span>readonly <a class="type-ref" href="#Uri">Uri</a>[]</span>
<div class="details collapse" id="details-3321">
<div class="comment"><p>The files that got deleted.</p>
</div>
</div>

## <a name="FilePermission"></a><span class="code-item" id=2296>FilePermission</span>

<div class="comment"><p>Permissions of a file.</p>
</div>

#### Enumeration Members

<a name="FilePermission.Readonly"></a><span class="ts" id=2297 data-target="#details-2297" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Readonly</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-2297">
<div class="comment"><p>The file is readonly.</p>
<p><em>Note:</em> All <code>FileStat</code> from a <code>FileSystemProvider</code> that is registered with
the option <code>isReadonly: true</code> will be implicitly handled as if <code>FilePermission.Readonly</code>
is set. As a consequence, it is not possible to have a readonly file system provider
registered where some <code>FileStat</code> are not readonly.</p>
</div>
</div>

## <a name="FileRenameEvent"></a><span class="code-item" id=3333>FileRenameEvent</span>

<div class="comment"><p>An event that is fired after files are renamed.</p>
</div>

#### Properties

<a name="FileRenameEvent.files"></a><span class="ts" id=3334 data-target="#details-3334" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">files</span><span>: </span>ReadonlyArray&lt;{newUri: <a class="type-ref" href="#Uri">Uri</a>, oldUri: <a class="type-ref" href="#Uri">Uri</a>}&gt;</span>
<div class="details collapse" id="details-3334">
<div class="comment"><p>The files that got renamed.</p>
</div>
</div>
