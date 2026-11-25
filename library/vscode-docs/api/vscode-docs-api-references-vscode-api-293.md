---
title: "VS Code API: <a name=\"ExtensionContext\"></a><span class=\"code-item\" id=2061>ExtensionContext</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ExtensionContext\"></a><span class=\"code-item\" id=2061>ExtensionContext</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-292.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-294.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ExtensionContext"></a><span class="code-item" id=2061>ExtensionContext</span> (cont. 1).

## <a name="ExtensionContext"></a><span class="code-item" id=2061>ExtensionContext</span> (cont. 1)

<a name="ExtensionContext.extensionPath"></a><span class="ts" id=2074 data-target="#details-2074" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">extensionPath</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2074">
<div class="comment"><p>The absolute file path of the directory containing the extension. Shorthand
notation for <a href="#TextDocument.uri">ExtensionContext.extensionUri.fsPath</a> (independent of the uri scheme).</p>
</div>
</div>

<a name="ExtensionContext.extensionUri"></a><span class="ts" id=2073 data-target="#details-2073" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">extensionUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-2073">
<div class="comment"><p>The uri of the directory containing the extension.</p>
</div>
</div>

<a name="ExtensionContext.globalState"></a><span class="ts" id=2067 data-target="#details-2067" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">globalState</span><span>: </span><a class="type-ref" href="#Memento">Memento</a> &#38; {setKeysForSync}</span>
<div class="details collapse" id="details-2067">
<div class="comment"><p>A memento object that stores state independent
of the current opened <a href="#workspace.workspaceFolders">workspace</a>.</p>
</div>
</div>

## <a name="ExtensionContext"></a><span class="code-item" id=2061>ExtensionContext</span> (cont. 2)

<a name="ExtensionContext.globalStoragePath"></a><span class="ts" id=2082 data-target="#details-2082" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">globalStoragePath</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2082">
<div class="comment"><p>An absolute file path in which the extension can store global state.
The directory might not exist on disk and creation is
up to the extension. However, the parent directory is guaranteed to be existent.</p>
<p>Use <a href="#ExtensionContext.globalState">globalState</a> to store key value data.</p>
<ul>
<li><em>deprecated</em> - Use <a href="#ExtensionContext.globalStorageUri">globalStorageUri</a> instead.</li>
</ul>
</div>
</div>

<a name="ExtensionContext.globalStorageUri"></a><span class="ts" id=2081 data-target="#details-2081" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">globalStorageUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-2081">
<div class="comment"><p>The uri of a directory in which the extension can store global state.
The directory might not exist on disk and creation is
up to the extension. However, the parent directory is guaranteed to be existent.</p>
<p>Use <a href="#ExtensionContext.globalState">globalState</a> to store key value data.</p>
<p><em>See also</em>
<a href="#FileSystem">workspace.fs</a> for how to read and write files and folders from
 an uri.</p>
</div>
</div>
