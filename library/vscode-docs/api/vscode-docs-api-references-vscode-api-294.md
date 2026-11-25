---
title: "VS Code API: <a name=\"ExtensionContext\"></a><span class=\"code-item\" id=2061>ExtensionContext</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ExtensionContext\"></a><span class=\"code-item\" id=2061>ExtensionContext</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-293.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-295.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ExtensionContext"></a><span class="code-item" id=2061>ExtensionContext</span> (cont. 3).

## <a name="ExtensionContext"></a><span class="code-item" id=2061>ExtensionContext</span> (cont. 3)

<a name="ExtensionContext.languageModelAccessInformation"></a><span class="ts" id=2087 data-target="#details-2087" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">languageModelAccessInformation</span><span>: </span><a class="type-ref" href="#LanguageModelAccessInformation">LanguageModelAccessInformation</a></span>
<div class="details collapse" id="details-2087">
<div class="comment"><p>An object that keeps information about how this extension can use language models.</p>
<p><em>See also</em>
<a href="#LanguageModelChat.sendRequest">LanguageModelChat.sendRequest</a></p>
</div>
</div>

<a name="ExtensionContext.logPath"></a><span class="ts" id=2084 data-target="#details-2084" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">logPath</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2084">
<div class="comment"><p>An absolute file path of a directory in which the extension can create log files.
The directory might not exist on disk and creation is up to the extension. However,
the parent directory is guaranteed to be existent.</p>
<ul>
<li><em>deprecated</em> - Use <a href="#ExtensionContext.logUri">logUri</a> instead.</li>
</ul>
</div>
</div>

<a name="ExtensionContext.logUri"></a><span class="ts" id=2083 data-target="#details-2083" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">logUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-2083">
<div class="comment"><p>The uri of a directory in which the extension can create log files.
The directory might not exist on disk and creation is up to the extension. However,
the parent directory is guaranteed to be existent.</p>
<p><em>See also</em>
<a href="#FileSystem">workspace.fs</a> for how to read and write files and folders from
 an uri.</p>
</div>
</div>

## <a name="ExtensionContext"></a><span class="code-item" id=2061>ExtensionContext</span> (cont. 4)

<a name="ExtensionContext.secrets"></a><span class="ts" id=2072 data-target="#details-2072" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">secrets</span><span>: </span><a class="type-ref" href="#SecretStorage">SecretStorage</a></span>
<div class="details collapse" id="details-2072">
<div class="comment"><p>A secret storage object that stores state independent
of the current opened <a href="#workspace.workspaceFolders">workspace</a>.</p>
</div>
</div>

<a name="ExtensionContext.storagePath"></a><span class="ts" id=2080 data-target="#details-2080" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">storagePath</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2080">
<div class="comment"><p>An absolute file path of a workspace specific directory in which the extension
can store private state. The directory might not exist on disk and creation is
up to the extension. However, the parent directory is guaranteed to be existent.</p>
<p>Use <a href="#ExtensionContext.workspaceState">workspaceState</a> or
<a href="#ExtensionContext.globalState">globalState</a> to store key value data.</p>
<ul>
<li><em>deprecated</em> - Use <a href="#ExtensionContext.storageUri">storageUri</a> instead.</li>
</ul>
</div>
</div>
