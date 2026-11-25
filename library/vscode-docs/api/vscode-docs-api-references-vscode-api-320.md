---
title: "VS Code API: <a name=\"FileType\"></a><span class=\"code-item\" id=2291>FileType</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileType\"></a><span class=\"code-item\" id=2291>FileType</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-319.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-321.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileType"></a><span class="code-item" id=2291>FileType</span>.

## <a name="FileType"></a><span class="code-item" id=2291>FileType</span>

<div class="comment"><p>Enumeration of file types. The types <code>File</code> and <code>Directory</code> can also be
a symbolic links, in that case use <code>FileType.File | FileType.SymbolicLink</code> and
<code>FileType.Directory | FileType.SymbolicLink</code>.</p>
</div>

#### Enumeration Members

<a name="FileType.Unknown"></a><span class="ts" id=2292 data-target="#details-2292" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Unknown</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-2292">
<div class="comment"><p>The file type is unknown.</p>
</div>
</div>

<a name="FileType.File"></a><span class="ts" id=2293 data-target="#details-2293" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">File</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-2293">
<div class="comment"><p>A regular file.</p>
</div>
</div>

<a name="FileType.Directory"></a><span class="ts" id=2294 data-target="#details-2294" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Directory</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-2294">
<div class="comment"><p>A directory.</p>
</div>
</div>

<a name="FileType.SymbolicLink"></a><span class="ts" id=2295 data-target="#details-2295" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SymbolicLink</span><span>: </span><span class="type-literal">64</span></span>
<div class="details collapse" id="details-2295">
<div class="comment"><p>A symbolic link to a file.</p>
</div>
</div>

## <a name="FileWillCreateEvent"></a><span class="code-item" id=3302>FileWillCreateEvent</span>

<div class="comment"><p>An event that is fired when files are going to be created.</p>
<p>To make modifications to the workspace before the files are created,
call the <a href="#FileWillCreateEvent.waitUntil">waitUntil</a>-function with a
thenable that resolves to a <a href="#WorkspaceEdit">workspace edit</a>.</p>
</div>

#### Properties

<a name="FileWillCreateEvent.files"></a><span class="ts" id=3304 data-target="#details-3304" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">files</span><span>: </span>readonly <a class="type-ref" href="#Uri">Uri</a>[]</span>
<div class="details collapse" id="details-3304">
<div class="comment"><p>The files that are going to be created.</p>
</div>
</div>

<a name="FileWillCreateEvent.token"></a><span class="ts" id=3303 data-target="#details-3303" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></span>
<div class="details collapse" id="details-3303">
<div class="comment"><p>A cancellation token.</p>
</div>
</div>

#### Methods
