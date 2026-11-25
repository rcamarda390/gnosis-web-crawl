---
title: "VS Code API: <a name=\"ExtensionContext\"></a><span class=\"code-item\" id=2061>ExtensionContext</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ExtensionContext\"></a><span class=\"code-item\" id=2061>ExtensionContext</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-294.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-296.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ExtensionContext"></a><span class="code-item" id=2061>ExtensionContext</span> (cont. 5).

## <a name="ExtensionContext"></a><span class="code-item" id=2061>ExtensionContext</span> (cont. 5)

<a name="ExtensionContext.storageUri"></a><span class="ts" id=2079 data-target="#details-2079" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">storageUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-2079">
<div class="comment"><p>The uri of a workspace specific directory in which the extension
can store private state. The directory might not exist and creation is
up to the extension. However, the parent directory is guaranteed to be existent.
The value is <code>undefined</code> when no workspace nor folder has been opened.</p>
<p>Use <a href="#ExtensionContext.workspaceState">workspaceState</a> or
<a href="#ExtensionContext.globalState">globalState</a> to store key value data.</p>
<p><em>See also</em>
<a href="#FileSystem">workspace.fs</a> for how to read and write files and folders from
 a uri.</p>
</div>
</div>

<a name="ExtensionContext.subscriptions"></a><span class="ts" id=2062 data-target="#details-2062" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">subscriptions</span><span>: </span>Array&lt;{dispose}&gt;</span>
<div class="details collapse" id="details-2062">
<div class="comment"><p>An array to which disposables can be added. When this
extension is deactivated the disposables will be disposed.</p>
<p><em>Note</em> that asynchronous dispose-functions aren&#39;t awaited.</p>
</div>
</div>

<a name="ExtensionContext.workspaceState"></a><span class="ts" id=2066 data-target="#details-2066" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">workspaceState</span><span>: </span><a class="type-ref" href="#Memento">Memento</a></span>
<div class="details collapse" id="details-2066">
<div class="comment"><p>A memento object that stores state in the context
of the currently opened <a href="#workspace.workspaceFolders">workspace</a>.</p>
</div>
</div>

#### Methods

## <a name="ExtensionContext"></a><span class="code-item" id=2061>ExtensionContext</span> (cont. 6)

<a name="ExtensionContext.asAbsolutePath"></a><span class="ts" id=2077 data-target="#details-2077" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">asAbsolutePath</span><span>(</span><span class="ident">relativePath</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2077">
<div class="comment"><p>Get the absolute path of a resource contained in the extension.</p>
<p><em>Note</em> that an absolute uri can be constructed via <a href="#Uri.joinPath">Uri.joinPath</a> and
<a href="#ExtensionContext.extensionUri">extensionUri</a>, e.g. <code>vscode.Uri.joinPath(context.extensionUri, relativePath);</code></p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">relativePath</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A relative path to a resource contained in the extension.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The absolute path of the resource.</p>
</div></td></tr>
</table>
</div>
</div>
