---
title: "VS Code API: <a name=\"McpHttpServerDefinition\"></a><span class=\"code-item\" id=5058>McpHttpServerDefinition</span> (cont."
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"McpHttpServerDefinition\"></a><span class=\"code-item\" id=5058>McpHttpServerDefinition</span> (cont.."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-403.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-405.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="McpHttpServerDefinition"></a><span class="code-item" id=5058>McpHttpServerDefinition</span> (cont..

## <a name="McpHttpServerDefinition"></a><span class="code-item" id=5058>McpHttpServerDefinition</span> (cont. 2)

<tr><td><a class="type-ref" href="#McpHttpServerDefinition">McpHttpServerDefinition</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="McpHttpServerDefinition.headers"></a><span class="ts" id=5067 data-target="#details-5067" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">headers</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">string</span>&gt;</span>
<div class="details collapse" id="details-5067">
<div class="comment"><p>Optional additional headers included with requests to the server&#39;s origin.
These headers are not sent to a different origin, including across redirects.</p>
</div>
</div>

<a name="McpHttpServerDefinition.label"></a><span class="ts" id=5065 data-target="#details-5065" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5065">
<div class="comment"><p>The human-readable name of the server.</p>
</div>
</div>

<a name="McpHttpServerDefinition.uri"></a><span class="ts" id=5066 data-target="#details-5066" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-5066">
<div class="comment"><p>The URI of the server. The editor will make a POST request to this URI
to begin each session.</p>
</div>
</div>

## <a name="McpHttpServerDefinition"></a><span class="code-item" id=5058>McpHttpServerDefinition</span> (cont. 3)

<a name="McpHttpServerDefinition.version"></a><span class="ts" id=5068 data-target="#details-5068" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">version</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5068">
<div class="comment"><p>Optional version identification for the server. If this changes, the
editor will indicate that tools have changed and prompt to refresh them.</p>
</div>
</div>

## <a name="McpServerDefinition"></a><span class="code-item" id=5069>McpServerDefinition</span>

<div class="comment"><p>Definitions that describe different types of Model Context Protocol servers,
which can be returned from the <a href="#McpServerDefinitionProvider">McpServerDefinitionProvider</a>.</p>
</div>

<a name="McpServerDefinition"></a><span class="ts" id=5069 data-target="#details-5069" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">McpServerDefinition</span><span>: </span><a class="type-ref" href="#McpStdioServerDefinition">McpStdioServerDefinition</a> &#124; <a class="type-ref" href="#McpHttpServerDefinition">McpHttpServerDefinition</a></span>

## <a name="McpServerDefinitionProvider"></a><span class="code-item" id=5070>McpServerDefinitionProvider&lt;T&gt;</span>

<div class="comment"><p>A type that can provide Model Context Protocol server definitions. This
should be registered using <a href="#lm.registerMcpServerDefinitionProvider">lm.registerMcpServerDefinitionProvider</a>
during extension activation.</p>
</div>

#### Events

<a name="McpServerDefinitionProvider.onDidChangeMcpServerDefinitions"></a><span class="ts" id=5072 data-target="#details-5072" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeMcpServerDefinitions</span><span>?</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-5072">
<div class="comment"><p>Optional event fired to signal that the set of available servers has changed.</p>
</div>
</div>

#### Methods
