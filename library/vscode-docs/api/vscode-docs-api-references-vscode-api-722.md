---
title: "VS Code API: <a name=\"WorkspaceEditMetadata\"></a><span class=\"code-item\" id=974>WorkspaceEditMetadata</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WorkspaceEditMetadata\"></a><span class=\"code-item\" id=974>WorkspaceEditMetadata</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-721.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-723.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WorkspaceEditMetadata"></a><span class="code-item" id=974>WorkspaceEditMetadata</span>.

## <a name="WorkspaceEditMetadata"></a><span class="code-item" id=974>WorkspaceEditMetadata</span>

<div class="comment"><p>Additional data about a workspace edit.</p>
</div>

#### Properties

<a name="WorkspaceEditMetadata.isRefactoring"></a><span class="ts" id=975 data-target="#details-975" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isRefactoring</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-975">
<div class="comment"><p>Signal to the editor that this edit is a refactoring.</p>
</div>
</div>

## <a name="WorkspaceFolder"></a><span class="code-item" id=3341>WorkspaceFolder</span>

<div class="comment"><p>A workspace folder is one of potentially many roots opened by the editor. All workspace folders
are equal which means there is no notion of an active or primary workspace folder.</p>
</div>

#### Properties

<a name="WorkspaceFolder.index"></a><span class="ts" id=3344 data-target="#details-3344" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">index</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3344">
<div class="comment"><p>The ordinal number of this workspace folder.</p>
</div>
</div>

<a name="WorkspaceFolder.name"></a><span class="ts" id=3343 data-target="#details-3343" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3343">
<div class="comment"><p>The name of this workspace folder. Defaults to
the basename of its <a href="#Uri.path">uri-path</a></p>
</div>
</div>

<a name="WorkspaceFolder.uri"></a><span class="ts" id=3342 data-target="#details-3342" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-3342">
<div class="comment"><p>The associated uri for this workspace folder.</p>
<p><em>Note:</em> The <a href="#Uri">Uri</a>-type was intentionally chosen such that future releases of the editor can support
workspace folders that are not stored on the local disk, e.g. <code>ftp://server/workspaces/foo</code>.</p>
</div>
</div>

## <a name="WorkspaceFolderPickOptions"></a><span class="code-item" id=527>WorkspaceFolderPickOptions</span>

<div class="comment"><p>Options to configure the behavior of the <a href="#WorkspaceFolder">workspace folder</a> pick UI.</p>
</div>

#### Properties

<a name="WorkspaceFolderPickOptions.ignoreFocusOut"></a><span class="ts" id=529 data-target="#details-529" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ignoreFocusOut</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-529">
<div class="comment"><p>Set to <code>true</code> to keep the picker open when focus moves to another part of the editor or to another window.
This setting is ignored on iPad and is always <code>false</code>.</p>
</div>
</div>

<a name="WorkspaceFolderPickOptions.placeHolder"></a><span class="ts" id=528 data-target="#details-528" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">placeHolder</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-528">
<div class="comment"><p>An optional string to show as placeholder in the input box to guide the user.</p>
</div>
</div>
