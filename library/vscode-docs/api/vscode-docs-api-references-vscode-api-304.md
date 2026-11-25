---
title: "VS Code API: <a name=\"FileStat\"></a><span class=\"code-item\" id=2298>FileStat</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileStat\"></a><span class=\"code-item\" id=2298>FileStat</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-303.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-305.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileStat"></a><span class="code-item" id=2298>FileStat</span>.

## <a name="FileStat"></a><span class="code-item" id=2298>FileStat</span>

<div class="comment"><p>The <code>FileStat</code>-type represents metadata about a file</p>
</div>

#### Properties

<a name="FileStat.ctime"></a><span class="ts" id=2300 data-target="#details-2300" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">ctime</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-2300">
<div class="comment"><p>The creation timestamp in milliseconds elapsed since January 1, 1970 00:00:00 UTC.</p>
</div>
</div>

<a name="FileStat.mtime"></a><span class="ts" id=2301 data-target="#details-2301" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">mtime</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-2301">
<div class="comment"><p>The modification timestamp in milliseconds elapsed since January 1, 1970 00:00:00 UTC.</p>
<p><em>Note:</em> If the file changed, it is important to provide an updated <code>mtime</code> that advanced
from the previous value. Otherwise there may be optimizations in place that will not show
the updated file contents in an editor for example.</p>
</div>
</div>

<a name="FileStat.permissions"></a><span class="ts" id=2303 data-target="#details-2303" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">permissions</span><span>?</span><span>: </span><a class="type-ref" href="#FilePermission">FilePermission</a></span>
<div class="details collapse" id="details-2303">
<div class="comment"><p>The permissions of the file, e.g. whether the file is readonly.</p>
<p><em>Note:</em> This value might be a bitmask, e.g. <code>FilePermission.Readonly | FilePermission.Other</code>.</p>
</div>
</div>

## <a name="FileStat"></a><span class="code-item" id=2298>FileStat</span> (cont. 1)

<a name="FileStat.size"></a><span class="ts" id=2302 data-target="#details-2302" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">size</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-2302">
<div class="comment"><p>The size in bytes.</p>
<p><em>Note:</em> If the file changed, it is important to provide an updated <code>size</code>. Otherwise there
may be optimizations in place that will not show the updated file contents in an editor for
example.</p>
</div>
</div>

<a name="FileStat.type"></a><span class="ts" id=2299 data-target="#details-2299" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">type</span><span>: </span><a class="type-ref" href="#FileType">FileType</a></span>
<div class="details collapse" id="details-2299">
<div class="comment"><p>The type of the file, e.g. is a regular file, a directory, or symbolic link
to a file.</p>
<p><em>Note:</em> This value might be a bitmask, e.g. <code>FileType.File | FileType.SymbolicLink</code>.</p>
</div>
</div>

## <a name="FileSystem"></a><span class="code-item" id=2383>FileSystem</span>

<div class="comment"><p>The file system interface exposes the editor&#39;s built-in and contributed
<a href="#FileSystemProvider">file system providers</a>. It allows extensions to work
with files from the local disk as well as files from remote places, like the
remote extension host or ftp-servers.</p>
<p><em>Note</em> that an instance of this interface is available as <a href="#workspace.fs">workspace.fs</a>.</p>
</div>

#### Methods
