---
title: "VS Code API: <a name=\"FileSystem\"></a><span class=\"code-item\" id=2383>FileSystem</span> (cont. 9)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileSystem\"></a><span class=\"code-item\" id=2383>FileSystem</span> (cont. 9)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-308.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-310.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileSystem"></a><span class="code-item" id=2383>FileSystem</span> (cont. 9).

## <a name="FileSystem"></a><span class="code-item" id=2383>FileSystem</span> (cont. 9)

<a name="FileSystem.writeFile"></a><span class="ts" id=2397 data-target="#details-2397" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">writeFile</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">content</span><span>: </span><span class="type-ref-ts">Uint8Array</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2397">
<div class="comment"><p>Write data to a file, replacing its entire contents.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri of the file.</p>
</div></td></tr>
<tr><td><span class="ident">content</span><span>: </span><span class="type-ref-ts">Uint8Array</span></td><td><div class="comment"><p>The new content of the file.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="FileSystemError"></a><span class="code-item" id=2304>FileSystemError</span>

<div class="comment"><p>A type that filesystem providers should use to signal errors.</p>
<p>This class has factory methods for common error-cases, like <code>FileNotFound</code> when
a file or folder doesn&#39;t exist, use them like so: <code>throw vscode.FileSystemError.FileNotFound(someUri);</code></p>
</div>

#### Static

<a name="FileSystemError.FileExists"></a><span class="ts" id=2309 data-target="#details-2309" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">FileExists</span><span>(</span><span class="ident">messageOrUri</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><a class="type-ref" href="#FileSystemError">FileSystemError</a></span>
<div class="details collapse" id="details-2309">
<div class="comment"><p>Create an error to signal that a file or folder already exists, e.g. when
creating but not overwriting a file.</p>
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
