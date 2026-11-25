---
title: "VS Code API: <a name=\"MarkedString\"></a><span class=\"code-item\" id=722>MarkedString</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"MarkedString\"></a><span class=\"code-item\" id=722>MarkedString</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-402.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-404.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="MarkedString"></a><span class="code-item" id=722>MarkedString</span>.

## <a name="MarkedString"></a><span class="code-item" id=722>MarkedString</span>

<div class="comment"><p>MarkedString can be used to render human-readable text. It is either a markdown string
or a code-block that provides a language and a code snippet. Note that
markdown strings will be sanitized - that means html will be escaped.</p>
<ul>
<li><em>deprecated</em> - This type is deprecated, please use <a href="#MarkdownString">MarkdownString</a> instead.</li>
</ul>
</div>

<a name="MarkedString"></a><span class="ts" id=722 data-target="#details-722" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">MarkedString</span><span>: </span><span class="type-intrinsic">string</span> &#124; {language: <span class="type-intrinsic">string</span>, value: <span class="type-intrinsic">string</span>}</span>

## <a name="McpHttpServerDefinition"></a><span class="code-item" id=5058>McpHttpServerDefinition</span>

<div class="comment"><p>McpHttpServerDefinition represents an MCP server available using the
Streamable HTTP transport.</p>
</div>

#### Constructors

## <a name="McpHttpServerDefinition"></a><span class="code-item" id=5058>McpHttpServerDefinition</span> (cont. 1)

<a name="McpHttpServerDefinition.McpHttpServerDefinition"></a><span class="ts" id=5060 data-target="#details-5060" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">McpHttpServerDefinition</span><span>(</span><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">headers</span><span>?</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">string</span>&gt;, <span class="ident">version</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#McpHttpServerDefinition">McpHttpServerDefinition</a></span>
<div class="details collapse" id="details-5060">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The human-readable name of the server.</p>
</div></td></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The URI of the server.</p>
</div></td></tr>
<tr><td><span class="ident">headers</span><span>?</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">string</span>&gt;</td><td><div class="comment"><p>Optional additional headers included with requests to the server&#39;s origin.</p>
</div></td></tr>
<tr><td><span class="ident">version</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
