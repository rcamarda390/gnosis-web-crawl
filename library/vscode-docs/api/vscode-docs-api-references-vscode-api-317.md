---
title: "VS Code API: <a name=\"FileSystemProvider\"></a><span class=\"code-item\" id=2334>FileSystemProvider</span> (cont. 9)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileSystemProvider\"></a><span class=\"code-item\" id=2334>FileSystemProvider</span> (cont. 9)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-316.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-318.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 9).

## <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 9)

<a name="FileSystemProvider.stat"></a><span class="ts" id=2344 data-target="#details-2344" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">stat</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><a class="type-ref" href="#FileStat">FileStat</a> &#124; <span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#FileStat">FileStat</a>&gt;</span>
<div class="details collapse" id="details-2344">
<div class="comment"><p>Retrieve metadata about a file.</p>
<p>Note that the metadata for symbolic links should be the metadata of the file they refer to.
Still, the <a href="#FileType.SymbolicLink">SymbolicLink</a>-type must be used in addition to the actual type, e.g.
<code>FileType.SymbolicLink | FileType.Directory</code>.</p>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.FileNotFound">FileNotFound</a> when <code>uri</code> doesn&#39;t exist.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the file to retrieve metadata about.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#FileStat">FileStat</a> &#124; <span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#FileStat">FileStat</a>&gt;</td><td><div class="comment"><p>The file metadata about the file.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 10)

<a name="FileSystemProvider.watch"></a><span class="ts" id=2337 data-target="#details-2337" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">watch</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">options</span><span>: </span>{excludes: readonly <span class="type-intrinsic">string</span>[], recursive: <span class="type-intrinsic">boolean</span>}<span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-2337">
<div class="comment"><p>Subscribes to file change events in the file or folder denoted by <code>uri</code>. For folders,
the option <code>recursive</code> indicates whether subfolders, sub-subfolders, etc. should
be watched for file changes as well. With <code>recursive: false</code>, only changes to the
files that are direct children of the folder should trigger an event.</p>
<p>The <code>excludes</code> array is used to indicate paths that should be excluded from file
watching. It is typically derived from the <code>files.watcherExclude</code> setting that
is configurable by the user. Each entry can be be:</p>
<ul>
<li>the absolute path to exclude</li>
<li>a relative path to exclude (for example <code>build/output</code>)</li>
<li>a simple glob pattern (for example <code>/build</code>, <code>output/</code>)</li>
</ul>
<p><em>Note</em> that case-sensitivity of the <a href="#excludes">excludes</a> patterns for built-in file system providers
will depend on the underlying file system: on Windows and macOS the matching will be case-insensitive and
on Linux it will be case-sensitive.</p>
<p>It is the file system provider&#39;s job to call <a href="#FileSystemProvider.onDidChangeFile">onDidChangeFile</a>
for every change given these rules. No event should be emitted for files that match any of the provided
excludes.</p>
</div>
<div class="signature callable-signature">
