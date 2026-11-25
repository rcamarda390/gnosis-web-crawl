---
title: "VS Code API: <a name=\"FileSystemProvider\"></a><span class=\"code-item\" id=2334>FileSystemProvider</span> (cont. 7)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileSystemProvider\"></a><span class=\"code-item\" id=2334>FileSystemProvider</span> (cont. 7)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-315.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-317.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 7).

## <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 7)

<a name="FileSystemProvider.rename"></a><span class="ts" id=2370 data-target="#details-2370" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">rename</span><span>(</span><span class="ident">oldUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">newUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">options</span><span>: </span>{overwrite: <span class="type-intrinsic">boolean</span>}<span>)</span><span>: </span><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2370">
<div class="comment"><p>Rename a file or folder.</p>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.FileNotFound">FileNotFound</a> when <code>oldUri</code> doesn&#39;t exist.</li>
</ul>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.FileNotFound">FileNotFound</a> when parent of <code>newUri</code> doesn&#39;t exist, e.g. no mkdirp-logic required.</li>
</ul>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.FileExists">FileExists</a> when <code>newUri</code> exists and when the <code>overwrite</code> option is not <code>true</code>.</li>
</ul>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.NoPermissions">NoPermissions</a> when permissions aren&#39;t sufficient.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">oldUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The existing file.</p>
</div></td></tr>
<tr><td><span class="ident">newUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The new location.</p>
</div></td></tr>

## <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 8)

<tr><td><span class="ident">options</span><span>: </span>{overwrite: <span class="type-intrinsic">boolean</span>}</td><td><div class="comment"><p>Defines if existing files should be overwritten.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
