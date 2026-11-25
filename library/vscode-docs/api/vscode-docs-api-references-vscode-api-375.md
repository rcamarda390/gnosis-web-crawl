---
title: "VS Code API: <a name=\"LanguageModelChatTool\"></a><span class=\"code-item\" id=5156>LanguageModelChatTool</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelChatTool\"></a><span class=\"code-item\" id=5156>LanguageModelChatTool</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-374.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-376.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelChatTool"></a><span class="code-item" id=5156>LanguageModelChatTool</span>.

## <a name="LanguageModelChatTool"></a><span class="code-item" id=5156>LanguageModelChatTool</span>

<div class="comment"><p>A tool that is available to the language model via <a href="#LanguageModelChatRequestOptions">LanguageModelChatRequestOptions</a>. A language model uses all the
properties of this interface to decide which tool to call, and how to call it.</p>
</div>

#### Properties

<a name="LanguageModelChatTool.description"></a><span class="ts" id=5158 data-target="#details-5158" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">description</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5158">
<div class="comment"><p>The description of the tool.</p>
</div>
</div>

<a name="LanguageModelChatTool.inputSchema"></a><span class="ts" id=5159 data-target="#details-5159" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">inputSchema</span><span>?</span><span>: </span><span class="type-intrinsic">object</span></span>
<div class="details collapse" id="details-5159">
<div class="comment"><p>A JSON schema for the input this tool accepts.</p>
</div>
</div>

<a name="LanguageModelChatTool.name"></a><span class="ts" id=5157 data-target="#details-5157" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5157">
<div class="comment"><p>The name of the tool.</p>
</div>
</div>

## <a name="LanguageModelChatToolMode"></a><span class="code-item" id=5160>LanguageModelChatToolMode</span>

<div class="comment"><p>A tool-calling mode for the language model to use.</p>
</div>

#### Enumeration Members

<a name="LanguageModelChatToolMode.Auto"></a><span class="ts" id=5161 data-target="#details-5161" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Auto</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-5161">
<div class="comment"><p>The language model can choose to call a tool or generate a message. Is the default.</p>
</div>
</div>

<a name="LanguageModelChatToolMode.Required"></a><span class="ts" id=5162 data-target="#details-5162" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Required</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-5162">
<div class="comment"><p>The language model must call one of the provided tools. Note- some models only support a single tool when using this
mode.</p>
</div>
</div>
