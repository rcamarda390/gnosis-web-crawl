---
title: "VS Code API: workspace (cont. 48)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 48)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-120.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-122.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 48).

## workspace (cont. 48)

<a name="workspace.registerFileSystemProvider"></a><span class="ts" id=3468 data-target="#details-3468" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerFileSystemProvider</span><span>(</span><span class="ident">scheme</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#FileSystemProvider">FileSystemProvider</a>, <span class="ident">options</span><span>?</span><span>: </span>{isCaseSensitive: <span class="type-intrinsic">boolean</span>, isReadonly: <span class="type-intrinsic">boolean</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a>}<span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-3468">
<div class="comment"><p>Register a filesystem provider for a given scheme, e.g. <code>ftp</code>.</p>
<p>There can only be one provider per scheme and an error is being thrown when a scheme
has been claimed by another provider or when it is reserved.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">scheme</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The uri-<a href="#Uri.scheme">scheme</a> the provider registers for.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#FileSystemProvider">FileSystemProvider</a></td><td><div class="comment"><p>The filesystem provider.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>?</span><span>: </span>{isCaseSensitive: <span class="type-intrinsic">boolean</span>, isReadonly: <span class="type-intrinsic">boolean</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a>}</td><td><div class="comment"><p>Immutable metadata about the provider.</p>

## workspace (cont. 49)

</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters this provider when being disposed.</p>
</div></td></tr>
</table>
</div>
</div>
