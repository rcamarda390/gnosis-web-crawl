---
title: "VS Code API: <a name=\"FileSystem\"></a><span class=\"code-item\" id=2383>FileSystem</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileSystem\"></a><span class=\"code-item\" id=2383>FileSystem</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-305.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-307.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileSystem"></a><span class="code-item" id=2383>FileSystem</span> (cont. 3).

## <a name="FileSystem"></a><span class="code-item" id=2383>FileSystem</span> (cont. 3)

<a name="FileSystem.delete"></a><span class="ts" id=2401 data-target="#details-2401" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">delete</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">options</span><span>?</span><span>: </span>{recursive: <span class="type-intrinsic">boolean</span>, useTrash: <span class="type-intrinsic">boolean</span>}<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2401">
<div class="comment"><p>Delete a file.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The resource that is to be deleted.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span>{recursive: <span class="type-intrinsic">boolean</span>, useTrash: <span class="type-intrinsic">boolean</span>}</td><td><div class="comment"><p>Defines if trash can should be used and if deletion of folders is recursive</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="FileSystem"></a><span class="code-item" id=2383>FileSystem</span> (cont. 4)

<a name="FileSystem.isWritableFileSystem"></a><span class="ts" id=2422 data-target="#details-2422" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isWritableFileSystem</span><span>(</span><span class="ident">scheme</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2422">
<div class="comment"><p>Check if a given file system supports writing files.</p>
<p>Keep in mind that just because a file system supports writing, that does
not mean that writes will always succeed. There may be permissions issues
or other errors that prevent writing a file.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">scheme</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The scheme of the filesystem, for example <code>file</code> or <code>git</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p><code>true</code> if the file system supports writing, <code>false</code> if it does not
support writing (i.e. it is readonly), and <code>undefined</code> if the editor does not
know about the filesystem.</p>
</div></td></tr>
</table>
</div>
</div>
