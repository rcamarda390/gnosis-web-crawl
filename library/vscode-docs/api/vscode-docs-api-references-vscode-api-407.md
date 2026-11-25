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
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-406.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-408.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="McpStdioServerDefinition"></a><span class="code-item" id=5044>McpStdioServerDefinition</span> (con.

## <a name="McpStdioServerDefinition"></a><span class="code-item" id=5044>McpStdioServerDefinition</span> (cont. 2)

<tr><td><span class="ident">env</span><span>?</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">number</span> &#124; <span class="type-literal">null</span>&gt;</td><td><div class="comment"><p>Optional additional environment information for the server.</p>
</div></td></tr>
<tr><td><span class="ident">version</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Optional version identification for the server.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#McpStdioServerDefinition">McpStdioServerDefinition</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="McpStdioServerDefinition.args"></a><span class="ts" id=5055 data-target="#details-5055" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">args</span><span>: </span><span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-5055">
<div class="comment"><p>Additional command-line arguments passed to the server.</p>
</div>
</div>

<a name="McpStdioServerDefinition.command"></a><span class="ts" id=5054 data-target="#details-5054" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5054">
<div class="comment"><p>The command used to start the server. Node.js-based servers may use
<code>process.execPath</code> to use the editor&#39;s version of Node.js to run the script.</p>
</div>
</div>

## <a name="McpStdioServerDefinition"></a><span class="code-item" id=5044>McpStdioServerDefinition</span> (cont. 3)

<a name="McpStdioServerDefinition.cwd"></a><span class="ts" id=5053 data-target="#details-5053" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cwd</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-5053">
<div class="comment"><p>The working directory used to start the server.</p>
</div>
</div>

<a name="McpStdioServerDefinition.env"></a><span class="ts" id=5056 data-target="#details-5056" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">env</span><span>: </span><span class="type-ref-ts">Record</span>&lt;<span class="type-intrinsic">string</span>, <span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">number</span> &#124; <span class="type-literal">null</span>&gt;</span>
<div class="details collapse" id="details-5056">
<div class="comment"><p>Optional additional environment information for the server. Variables
in this environment will overwrite or remove (if null) the default
environment variables of the editor&#39;s extension host.</p>
</div>
</div>

<a name="McpStdioServerDefinition.label"></a><span class="ts" id=5052 data-target="#details-5052" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5052">
<div class="comment"><p>The human-readable name of the server.</p>
</div>
</div>
