---
title: "VS Code API: <a name=\"FileSystemError\"></a><span class=\"code-item\" id=2304>FileSystemError</span> (cont. 6)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileSystemError\"></a><span class=\"code-item\" id=2304>FileSystemError</span> (cont. 6)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-311.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-313.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileSystemError"></a><span class="code-item" id=2304>FileSystemError</span> (cont. 6).

## <a name="FileSystemError"></a><span class="code-item" id=2304>FileSystemError</span> (cont. 6)

<a name="FileSystemError.FileSystemError"></a><span class="ts" id=2324 data-target="#details-2324" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">FileSystemError</span><span>(</span><span class="ident">messageOrUri</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><a class="type-ref" href="#FileSystemError">FileSystemError</a></span>
<div class="details collapse" id="details-2324">
<div class="comment"><p>Creates a new filesystem error.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">messageOrUri</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>Message or uri.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#FileSystemError">FileSystemError</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="FileSystemError.code"></a><span class="ts" id=2326 data-target="#details-2326" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">code</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2326">
<div class="comment"><p>A code that identifies this error.</p>
<p>Possible values are names of errors, like <a href="#FileSystemError.FileNotFound">FileNotFound</a>,
or <code>Unknown</code> for unspecified errors.</p>
</div>
</div>

## <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span>

<div class="comment"><p>The filesystem provider defines what the editor needs to read, write, discover,
and to manage files and folders. It allows extensions to serve files from remote places,
like ftp-servers, and to seamlessly integrate those into the editor.</p>
<ul>
<li><em>Note 1:</em> The filesystem provider API works with <a href="#Uri">uris</a> and assumes hierarchical
paths, e.g. <code>foo:/my/path</code> is a child of <code>foo:/my/</code> and a parent of <code>foo:/my/path/deeper</code>.</li>
<li><em>Note 2:</em> There is an activation event <code>onFileSystem:&lt;scheme&gt;</code> that fires when a file
or folder is being accessed.</li>
<li><em>Note 3:</em> The word &#39;file&#39; is often used to denote all <a href="#FileType">kinds</a> of files, e.g.
folders, symbolic links, and regular files.</li>
</ul>
</div>

#### Events

<a name="FileSystemProvider.onDidChangeFile"></a><span class="ts" id=2335 data-target="#details-2335" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeFile</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#FileChangeEvent">FileChangeEvent</a>[]&gt;</span>
<div class="details collapse" id="details-2335">
<div class="comment"><p>An event to signal that a resource has been created, changed, or deleted. This
event should fire for resources that are being <a href="#FileSystemProvider.watch">watched</a>
by clients of this provider.</p>
<p><em>Note:</em> It is important that the metadata of the file that changed provides an
updated <code>mtime</code> that advanced from the previous value in the <a href="#FileStat">stat</a> and a
correct <code>size</code> value. Otherwise there may be optimizations in place that will not show
the change in an editor for example.</p>
</div>
</div>

#### Methods
