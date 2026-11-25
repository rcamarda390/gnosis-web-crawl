---
title: "VS Code API: <a name=\"McpStdioServerDefinition\"></a><span class=\"code-item\" id=5044>McpStdioServerDefinition</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"McpStdioServerDefinition\"></a><span class=\"code-item\" id=5044>McpStdioServerDefinition</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-405.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-407.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="McpStdioServerDefinition"></a><span class="code-item" id=5044>McpStdioServerDefinition</span>.

## <a name="McpStdioServerDefinition"></a><span class="code-item" id=5044>McpStdioServerDefinition</span>

<div class="comment"><p>McpStdioServerDefinition represents an MCP server available by running
a local process and operating on its stdin and stdout streams. The process
will be spawned as a child process of the extension host and by default
will not run in a shell environment.</p>
</div>

#### Constructors

## <a name="McpStdioServerDefinition"></a><span class="code-item" id=5044>McpStdioServerDefinition</span> (cont. 1)

<a name="McpStdioServerDefinition.McpStdioServerDefinition"></a><span class="ts" id=5046 data-target="#details-5046" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">McpStdioServerDefinition</span><span>(</span><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">args</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>[], <span class="ident">env</span><span>?</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">number</span> &#124; <span class="type-literal">null</span>&gt;, <span class="ident">version</span><span>?</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#McpStdioServerDefinition">McpStdioServerDefinition</a></span>
<div class="details collapse" id="details-5046">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The human-readable name of the server.</p>
</div></td></tr>
<tr><td><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The command used to start the server.</p>
</div></td></tr>
<tr><td><span class="ident">args</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>[]</td><td><div class="comment"><p>Additional command-line arguments passed to the server.</p>
</div></td></tr>
