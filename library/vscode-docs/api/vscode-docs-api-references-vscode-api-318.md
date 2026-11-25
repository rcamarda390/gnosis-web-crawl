---
title: "VS Code API: <a name=\"FileSystemProvider\"></a><span class=\"code-item\" id=2334>FileSystemProvider</span> (cont. 11)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileSystemProvider\"></a><span class=\"code-item\" id=2334>FileSystemProvider</span> (cont. 11)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-317.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-319.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 11).

## <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 11)

<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the file or folder to be watched.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span>{excludes: readonly <span class="type-intrinsic">string</span>[], recursive: <span class="type-intrinsic">boolean</span>}</td><td><div class="comment"><p>Configures the watch.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A disposable that tells the provider to stop watching the <code>uri</code>.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 12)

<a name="FileSystemProvider.writeFile"></a><span class="ts" id=2356 data-target="#details-2356" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">writeFile</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">content</span><span>: </span><span class="type-ref-ts">Uint8Array</span>, <span class="ident">options</span><span>: </span>{create: <span class="type-intrinsic">boolean</span>, overwrite: <span class="type-intrinsic">boolean</span>}<span>)</span><span>: </span><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2356">
<div class="comment"><p>Write data to a file, replacing its entire contents.</p>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.FileNotFound">FileNotFound</a> when <code>uri</code> doesn&#39;t exist and <code>create</code> is not set.</li>
</ul>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.FileNotFound">FileNotFound</a> when the parent of <code>uri</code> doesn&#39;t exist and <code>create</code> is set, e.g. no mkdirp-logic required.</li>
</ul>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.FileExists">FileExists</a> when <code>uri</code> already exists, <code>create</code> is set but <code>overwrite</code> is not set.</li>
</ul>
<ul>
<li><em>throws</em> - <a href="#FileSystemError.NoPermissions">NoPermissions</a> when permissions aren&#39;t sufficient.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the file.</p>
</div></td></tr>

## <a name="FileSystemProvider"></a><span class="code-item" id=2334>FileSystemProvider</span> (cont. 13)

<tr><td><span class="ident">content</span><span>: </span><span class="type-ref-ts">Uint8Array</span></td><td><div class="comment"><p>The new content of the file.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span>{create: <span class="type-intrinsic">boolean</span>, overwrite: <span class="type-intrinsic">boolean</span>}</td><td><div class="comment"><p>Defines if missing files should or must be created.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
