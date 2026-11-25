---
title: "VS Code API: <a name=\"FileSystemProvider\"></a><span class=\"code-item\" id=2334>FileSystemProvider</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileSystemProvider\"></a><span class=\"code-item\" id=2334>FileSystemProvider</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-312.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-314.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 1).

## <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 1)

<a name="FileSystemProvider.copy"></a><span class="ts" id=2377 data-target="#details-2377" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">copy</span><span>(</span><span class="ident">source</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">destination</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">options</span><span>: </span>{overwrite: <span class="type-intrinsic">boolean</span>}<span>)</span><span>: </span><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2377">
<div class="comment"><p>Copy files or folders. Implementing this function is optional but it will speedup
the copy operation.</p>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.FileNotFound">FileNotFound</a> when <code>source</code> doesn&#39;t exist.</li>
</ul>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.FileNotFound">FileNotFound</a> when parent of <code>destination</code> doesn&#39;t exist, e.g. no mkdirp-logic required.</li>
</ul>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.FileExists">FileExists</a> when <code>destination</code> exists and when the <code>overwrite</code> option is not <code>true</code>.</li>
</ul>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.NoPermissions">NoPermissions</a> when permissions aren&#39;t sufficient.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">source</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The existing file.</p>
</div></td></tr>
<tr><td><span class="ident">destination</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The destination location.</p>
</div></td></tr>

## <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 2)

<tr><td><span class="ident">options</span><span>: </span>{overwrite: <span class="type-intrinsic">boolean</span>}</td><td><div class="comment"><p>Defines if existing files should be overwritten.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
