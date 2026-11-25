---
title: "VS Code API: workspace"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-98.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-100.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace.

## workspace

<div class="comment"><p>Namespace for dealing with the current workspace. A workspace is the collection of one
or more folders that are opened in an editor window (instance).</p>
<p>It is also possible to open an editor without a workspace. For example, when you open a
new editor window by selecting a file from your platform&#39;s File menu, you will not be
inside a workspace. In this mode, some of the editor&#39;s capabilities are reduced but you can
still open text files and edit them.</p>
<p>Refer to <a href="https://code.visualstudio.com/docs/editor/workspaces">https://code.visualstudio.com/docs/editor/workspaces</a> for more information on
the concept of workspaces.</p>
<p>The workspace offers support for <a href="#workspace.createFileSystemWatcher">listening</a> to fs
events and for <a href="#workspace.findFiles">finding</a> files. Both perform well and run <em>outside</em>
the editor-process so that they should be always used instead of nodejs-equivalents.</p>
</div>

#### Variables

<a name="workspace.fs"></a><span class="ts" id=3512 data-target="#details-3512" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">fs</span><span>: </span><a class="type-ref" href="#FileSystem">FileSystem</a></span>
<div class="details collapse" id="details-3512">
<div class="comment"><p>A <a href="#FileSystem">file system</a> instance that allows to interact with local and remote
files, e.g. <code>vscode.workspace.fs.readDirectory(someUri)</code> allows to retrieve all entries
of a directory or <code>vscode.workspace.fs.stat(anotherUri)</code> returns the meta data for a
file.</p>
</div>
</div>

## workspace (cont. 1)

<a name="workspace.isTrusted"></a><span class="ts" id=3537 data-target="#details-3537" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isTrusted</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3537">
<div class="comment"><p>When true, the user has explicitly trusted the contents of the workspace.</p>
</div>
</div>

<a name="workspace.name"></a><span class="ts" id=3515 data-target="#details-3515" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">undefined</span></span>
<div class="details collapse" id="details-3515">
<div class="comment"><p>The name of the workspace. <code>undefined</code> when no workspace
has been opened.</p>
<p>Refer to <a href="https://code.visualstudio.com/docs/editor/workspaces">https://code.visualstudio.com/docs/editor/workspaces</a> for more information on
the concept of workspaces.</p>
</div>
</div>

<a name="workspace.notebookDocuments"></a><span class="ts" id=3524 data-target="#details-3524" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">notebookDocuments</span><span>: </span>readonly <a class="type-ref" href="#NotebookDocument">NotebookDocument</a>[]</span>
<div class="details collapse" id="details-3524">
<div class="comment"><p>All notebook documents currently known to the editor.</p>
</div>
</div>
