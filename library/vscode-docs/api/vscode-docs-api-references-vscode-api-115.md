---
title: "VS Code API: workspace (cont. 36)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 36)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-114.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-116.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 36).

## workspace (cont. 36)

<a name="workspace.encode"></a><span class="ts" id=3502 data-target="#details-3502" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">encode</span><span>(</span><span class="ident">content</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>: </span>{encoding: <span class="type-intrinsic">string</span>}<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt;&gt;</span>
<div class="details collapse" id="details-3502">
<div class="comment"><p>Encodes the content of a <code>string</code> to a <code>Uint8Array</code> using the
provided encoding.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">content</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The content to decode as a <code>string</code>.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span>{encoding: <span class="type-intrinsic">string</span>}</td><td><div class="comment"><p>Additional context for picking the encoding.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt;&gt;</td><td><div class="comment"><p>A thenable that resolves to the encoded <code>Uint8Array</code>.</p>
</div></td></tr>
</table>
</div>
</div>

## workspace (cont. 37)

<a name="workspace.encode"></a><span class="ts" id=3507 data-target="#details-3507" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">encode</span><span>(</span><span class="ident">content</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>: </span>{uri: <a class="type-ref" href="#Uri">Uri</a>}<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt;&gt;</span>
<div class="details collapse" id="details-3507">
<div class="comment"><p>Encodes the content of a <code>string</code> to a <code>Uint8Array</code>.</p>
<p>The encoding is picked based on settings.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">content</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The content to decode as a <code>string</code>.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span>{uri: <a class="type-ref" href="#Uri">Uri</a>}</td><td><div class="comment"><p>Additional context for picking the encoding.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt;&gt;</td><td><div class="comment"><p>A thenable that resolves to the encoded <code>Uint8Array</code>.</p>
</div></td></tr>
</table>
</div>
</div>
