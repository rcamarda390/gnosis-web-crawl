---
title: "VS Code API: workspace (cont. 18)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 18)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-106.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-108.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 18).

## workspace (cont. 18)

<a name="workspace.asRelativePath"></a><span class="ts" id=3391 data-target="#details-3391" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">asRelativePath</span><span>(</span><span class="ident">pathOrUri</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Uri">Uri</a>, <span class="ident">includeWorkspaceFolder</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3391">
<div class="comment"><p>Returns a path that is relative to the workspace folder or folders.</p>
<p>When there are no <a href="#workspace.workspaceFolders">workspace folders</a> or when the path
is not contained in them, the input is returned.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">pathOrUri</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>A path or uri. When a uri is given its <a href="#Uri.fsPath">fsPath</a> is used.</p>
</div></td></tr>
<tr><td><span class="ident">includeWorkspaceFolder</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>When <code>true</code> and when the given path is contained inside a
workspace folder the name of the workspace is prepended. Defaults to <code>true</code> when there are
multiple workspace folders and <code>false</code> otherwise.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A path relative to the root or the input.</p>
</div></td></tr>
</table>
</div>
</div>

## workspace (cont. 19)

<a name="workspace.createFileSystemWatcher"></a><span class="ts" id=3403 data-target="#details-3403" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createFileSystemWatcher</span><span>(</span><span class="ident">globPattern</span><span>: </span><a class="type-ref" href="#GlobPattern">GlobPattern</a>, <span class="ident">ignoreCreateEvents</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span>, <span class="ident">ignoreChangeEvents</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span>, <span class="ident">ignoreDeleteEvents</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><a class="type-ref" href="#FileSystemWatcher">FileSystemWatcher</a></span>
<div class="details collapse" id="details-3403">
<div class="comment"><p>Creates a file system watcher that is notified on file events (create, change, delete)
depending on the parameters provided.</p>
<p>By default, all opened <a href="#workspace.workspaceFolders">workspace folders</a> will be watched
for file changes recursively.</p>
<p>Additional paths can be added for file watching by providing a <a href="#RelativePattern">RelativePattern</a> with
a <code>base</code> path to watch. If the path is a folder and the <code>pattern</code> is complex (e.g. contains
<code></code> or path segments), it will be watched recursively and otherwise will be watched
non-recursively (i.e. only changes to the first level of the path will be reported).</p>
<p><em>Note</em> that paths that do not exist in the file system will be monitored with a delay until
created and then watched depending on the parameters provided. If a watched path is deleted,
the watcher will suspend and not report any events until the path is created again.</p>
<p>If possible, keep the use of recursive watchers to a minimum because recursive file watching
is quite resource intense.</p>
