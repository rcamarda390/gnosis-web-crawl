---
title: "VS Code API: <a name=\"LanguageModelToolResult\"></a><span class=\"code-item\" id=5189>LanguageModelToolResult</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelToolResult\"></a><span class=\"code-item\" id=5189>LanguageModelToolResult</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-385.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-387.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelToolResult"></a><span class="code-item" id=5189>LanguageModelToolResult</span>.

## <a name="LanguageModelToolResult"></a><span class="code-item" id=5189>LanguageModelToolResult</span>

<div class="comment"><p>A result returned from a tool invocation. If using <code>vscode/prompt-tsx</code>, this result may be rendered using a <code>ToolResult</code>.</p>
</div>

#### Constructors

<a name="LanguageModelToolResult.LanguageModelToolResult"></a><span class="ts" id=5191 data-target="#details-5191" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">LanguageModelToolResult</span><span>(</span><span class="ident">content</span><span>: </span><span class="type-intrinsic">unknown</span>[]<span>)</span><span>: </span><a class="type-ref" href="#LanguageModelToolResult">LanguageModelToolResult</a></span>
<div class="details collapse" id="details-5191">
<div class="comment"><p>Create a LanguageModelToolResult</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">content</span><span>: </span><span class="type-intrinsic">unknown</span>[]</td><td><div class="comment"><p>A list of tool result content parts</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelToolResult">LanguageModelToolResult</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="LanguageModelToolResult.content"></a><span class="ts" id=5193 data-target="#details-5193" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">content</span><span>: </span><span class="type-intrinsic">unknown</span>[]</span>
<div class="details collapse" id="details-5193">
<div class="comment"><p>A list of tool result content parts. Includes <code>unknown</code> because this list may be extended with new content types in
the future.</p>
<p><em>See also</em>
<a href="#lm.invokeTool">lm.invokeTool</a>.</p>
</div>
</div>

## <a name="LanguageModelToolResultPart"></a><span class="code-item" id=5172>LanguageModelToolResultPart</span>

<div class="comment"><p>The result of a tool call. This is the counterpart of a <a href="#LanguageModelToolCallPart">tool call</a> and
it can only be included in the content of a User message</p>
</div>

#### Constructors

<a name="LanguageModelToolResultPart.LanguageModelToolResultPart"></a><span class="ts" id=5174 data-target="#details-5174" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">LanguageModelToolResultPart</span><span>(</span><span class="ident">callId</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">content</span><span>: </span><span class="type-intrinsic">unknown</span>[]<span>)</span><span>: </span><a class="type-ref" href="#LanguageModelToolResultPart">LanguageModelToolResultPart</a></span>
<div class="details collapse" id="details-5174">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">callId</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The ID of the tool call.</p>
</div></td></tr>
<tr><td><span class="ident">content</span><span>: </span><span class="type-intrinsic">unknown</span>[]</td><td><div class="comment"><p>The content of the tool result.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#LanguageModelToolResultPart">LanguageModelToolResultPart</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties
