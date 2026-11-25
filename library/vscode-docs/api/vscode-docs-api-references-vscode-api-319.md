---
title: "VS Code API: <a name=\"FileSystemWatcher\"></a><span class=\"code-item\" id=488>FileSystemWatcher</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileSystemWatcher\"></a><span class=\"code-item\" id=488>FileSystemWatcher</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-318.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-320.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileSystemWatcher"></a><span class="code-item" id=488>FileSystemWatcher</span>.

## <a name="FileSystemWatcher"></a><span class="code-item" id=488>FileSystemWatcher</span>

<div class="comment"><p>A file system watcher notifies about changes to files and folders
on disk or from other <a href="#FileSystemProvider">FileSystemProviders</a>.</p>
<p>To get an instance of a <code>FileSystemWatcher</code> use
<a href="#workspace.createFileSystemWatcher">createFileSystemWatcher</a>.</p>
</div>

#### Events

<a name="FileSystemWatcher.onDidChange"></a><span class="ts" id=493 data-target="#details-493" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChange</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#Uri">Uri</a>&gt;</span>
<div class="details collapse" id="details-493">
<div class="comment"><p>An event which fires on file/folder change.</p>
</div>
</div>

<a name="FileSystemWatcher.onDidCreate"></a><span class="ts" id=492 data-target="#details-492" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidCreate</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#Uri">Uri</a>&gt;</span>
<div class="details collapse" id="details-492">
<div class="comment"><p>An event which fires on file/folder creation.</p>
</div>
</div>

<a name="FileSystemWatcher.onDidDelete"></a><span class="ts" id=494 data-target="#details-494" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidDelete</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#Uri">Uri</a>&gt;</span>
<div class="details collapse" id="details-494">
<div class="comment"><p>An event which fires on file/folder deletion.</p>
</div>
</div>

#### Properties

## <a name="FileSystemWatcher"></a><span class="code-item" id=488>FileSystemWatcher</span> (cont. 1)

<a name="FileSystemWatcher.ignoreChangeEvents"></a><span class="ts" id=490 data-target="#details-490" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ignoreChangeEvents</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-490">
<div class="comment"><p>true if this file system watcher has been created such that
it ignores change file system events.</p>
</div>
</div>

<a name="FileSystemWatcher.ignoreCreateEvents"></a><span class="ts" id=489 data-target="#details-489" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ignoreCreateEvents</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-489">
<div class="comment"><p>true if this file system watcher has been created such that
it ignores creation file system events.</p>
</div>
</div>

<a name="FileSystemWatcher.ignoreDeleteEvents"></a><span class="ts" id=491 data-target="#details-491" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ignoreDeleteEvents</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-491">
<div class="comment"><p>true if this file system watcher has been created such that
it ignores delete file system events.</p>
</div>
</div>

#### Methods

## <a name="FileSystemWatcher"></a><span class="code-item" id=488>FileSystemWatcher</span> (cont. 2)

<a name="FileSystemWatcher.dispose"></a><span class="ts" id=496 data-target="#details-496" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">any</span></span>
<div class="details collapse" id="details-496">
<div class="comment"><p>Dispose this object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">any</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
