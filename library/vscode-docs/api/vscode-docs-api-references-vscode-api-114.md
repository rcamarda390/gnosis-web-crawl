---
title: "VS Code API: workspace (cont. 34)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 34)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-113.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-115.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 34).

## workspace (cont. 34)

<a name="workspace.decode"></a><span class="ts" id=3494 data-target="#details-3494" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">decode</span><span>(</span><span class="ident">content</span><span>: </span><span class="type-ref-ts">Uint8Array</span>, <span class="ident">options</span><span>: </span>{uri: <a class="type-ref" href="#Uri">Uri</a>}<span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>&gt;</span>
<div class="details collapse" id="details-3494">
<div class="comment"><p>Decodes the content from a <code>Uint8Array</code> to a <code>string</code>. You MUST
provide the entire content at once to ensure that the encoding
can properly apply. Do not use this method to decode content
in chunks, as that may lead to incorrect results.</p>
<p>The encoding is picked based on settings and the content
of the buffer (for example byte order marks).</p>
<p><em>Note</em> that if you decode content that is unsupported by the
encoding, the result may contain substitution characters as
appropriate.</p>
<ul>
<li><em>throws</em> - This method will throw an error when the content is binary.</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">content</span><span>: </span><span class="type-ref-ts">Uint8Array</span></td><td><div class="comment"><p>The content to decode as a <code>Uint8Array</code>.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span>{uri: <a class="type-ref" href="#Uri">Uri</a>}</td><td><div class="comment"><p>Additional context for picking the encoding.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>&gt;</td><td><div class="comment"><p>A thenable that resolves to the decoded <code>string</code>.</p>

## workspace (cont. 35)

</div></td></tr>
</table>
</div>
</div>

<a name="workspace.encode"></a><span class="ts" id=3500 data-target="#details-3500" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">encode</span><span>(</span><span class="ident">content</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt;&gt;</span>
<div class="details collapse" id="details-3500">
<div class="comment"><p>Encodes the content of a <code>string</code> to a <code>Uint8Array</code>.</p>
<p>Will pick an encoding based on settings.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">content</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The content to decode as a <code>string</code>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-ref-ts">Uint8Array</span>&lt;<span class="type-ref-ts">ArrayBufferLike</span>&gt;&gt;</td><td><div class="comment"><p>A thenable that resolves to the encoded <code>Uint8Array</code>.</p>
</div></td></tr>
</table>
</div>
</div>
