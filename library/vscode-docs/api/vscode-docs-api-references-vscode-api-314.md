---
title: "VS Code API: <a name=\"FileSystemProvider\"></a><span class=\"code-item\" id=2334>FileSystemProvider</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileSystemProvider\"></a><span class=\"code-item\" id=2334>FileSystemProvider</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-313.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-315.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 3).

## <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 3)

<a name="FileSystemProvider.createDirectory"></a><span class="ts" id=2350 data-target="#details-2350" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createDirectory</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2350">
<div class="comment"><p>Create a new directory (Note, that new files are created via <code>write</code>-calls).</p>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.FileNotFound">FileNotFound</a> when the parent of <code>uri</code> doesn&#39;t exist, e.g. no mkdirp-logic required.</li>
</ul>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.FileExists">FileExists</a> when <code>uri</code> already exists.</li>
</ul>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.NoPermissions">NoPermissions</a> when permissions aren&#39;t sufficient.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the new folder.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 4)

<a name="FileSystemProvider.delete"></a><span class="ts" id=2364 data-target="#details-2364" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">delete</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">options</span><span>: </span>{recursive: <span class="type-intrinsic">boolean</span>}<span>)</span><span>: </span><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2364">
<div class="comment"><p>Delete a file.</p>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.FileNotFound">FileNotFound</a> when <code>uri</code> doesn&#39;t exist.</li>
</ul>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.NoPermissions">NoPermissions</a> when permissions aren&#39;t sufficient.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The resource that is to be deleted.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span>{recursive: <span class="type-intrinsic">boolean</span>}</td><td><div class="comment"><p>Defines if deletion of folders is recursive.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
