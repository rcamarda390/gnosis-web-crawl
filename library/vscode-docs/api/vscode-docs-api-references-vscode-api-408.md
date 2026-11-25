---
title: "VS Code API: <a name=\"McpStdioServerDefinition\"></a><span class=\"code-item\" id=5044>McpStdioServerDefinition</span> (con"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"McpStdioServerDefinition\"></a><span class=\"code-item\" id=5044>McpStdioServerDefinition</span> (con."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-407.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-409.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="McpStdioServerDefinition"></a><span class="code-item" id=5044>McpStdioServerDefinition</span> (con.

## <a name="McpStdioServerDefinition"></a><span class="code-item" id=5044>McpStdioServerDefinition</span> (cont. 4)

<a name="McpStdioServerDefinition.version"></a><span class="ts" id=5057 data-target="#details-5057" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">version</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5057">
<div class="comment"><p>Optional version identification for the server. If this changes, the
editor will indicate that tools have changed and prompt to refresh them.</p>
</div>
</div>

## <a name="Memento"></a><span class="code-item" id=2088>Memento</span>

<div class="comment"><p>A memento represents a storage utility. It can store and retrieve
values.</p>
</div>

#### Methods

<a name="Memento.get"></a><span class="ts" id=2092 data-target="#details-2092" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">get</span><span>&lt;</span>T<span>&gt;</span><span>(</span><span class="ident">key</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-ref">T</span></span>
<div class="details collapse" id="details-2092">
<div class="comment"><p>Return a value.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">key</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A string.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">T</span></td><td><div class="comment"><p>The stored value or <code>undefined</code>.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="Memento"></a><span class="code-item" id=2088>Memento</span> (cont. 1)

<a name="Memento.get"></a><span class="ts" id=2095 data-target="#details-2095" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">get</span><span>&lt;</span>T<span>&gt;</span><span>(</span><span class="ident">key</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">defaultValue</span><span>: </span><span class="type-ref">T</span><span>)</span><span>: </span><span class="type-ref">T</span></span>
<div class="details collapse" id="details-2095">
<div class="comment"><p>Return a value.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">key</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A string.</p>
</div></td></tr>
<tr><td><span class="ident">defaultValue</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>A value that should be returned when there is no
value (<code>undefined</code>) with the given key.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">T</span></td><td><div class="comment"><p>The stored value or the defaultValue.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="Memento"></a><span class="code-item" id=2088>Memento</span> (cont. 2)

<a name="Memento.keys"></a><span class="ts" id=2090 data-target="#details-2090" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">keys</span><span>(</span><span>)</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-2090">
<div class="comment"><p>Returns the stored keys.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td>readonly <span class="type-intrinsic">string</span>[]</td><td><div class="comment"><p>The stored keys.</p>
</div></td></tr>
</table>
</div>
</div>
