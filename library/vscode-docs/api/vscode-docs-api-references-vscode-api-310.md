---
title: "VS Code API: <a name=\"FileSystemError\"></a><span class=\"code-item\" id=2304>FileSystemError</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FileSystemError\"></a><span class=\"code-item\" id=2304>FileSystemError</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-309.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-311.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FileSystemError"></a><span class="code-item" id=2304>FileSystemError</span> (cont. 1).

## <a name="FileSystemError"></a><span class="code-item" id=2304>FileSystemError</span> (cont. 1)

<a name="FileSystemError.FileIsADirectory"></a><span class="ts" id=2315 data-target="#details-2315" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">FileIsADirectory</span><span>(</span><span class="ident">messageOrUri</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><a class="type-ref" href="#FileSystemError">FileSystemError</a></span>
<div class="details collapse" id="details-2315">
<div class="comment"><p>Create an error to signal that a file is a folder.</p>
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

## <a name="FileSystemError"></a><span class="code-item" id=2304>FileSystemError</span> (cont. 2)

<a name="FileSystemError.FileNotADirectory"></a><span class="ts" id=2312 data-target="#details-2312" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">FileNotADirectory</span><span>(</span><span class="ident">messageOrUri</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><a class="type-ref" href="#FileSystemError">FileSystemError</a></span>
<div class="details collapse" id="details-2312">
<div class="comment"><p>Create an error to signal that a file is not a folder.</p>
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

## <a name="FileSystemError"></a><span class="code-item" id=2304>FileSystemError</span> (cont. 3)

<a name="FileSystemError.FileNotFound"></a><span class="ts" id=2306 data-target="#details-2306" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">FileNotFound</span><span>(</span><span class="ident">messageOrUri</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><a class="type-ref" href="#FileSystemError">FileSystemError</a></span>
<div class="details collapse" id="details-2306">
<div class="comment"><p>Create an error to signal that a file or folder wasn&#39;t found.</p>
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
