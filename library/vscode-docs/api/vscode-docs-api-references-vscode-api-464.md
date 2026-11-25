---
title: "VS Code API: <a name=\"ProvideLanguageModelChatResponseOptions\"></a><span class=\"code-item\" id=5080>ProvideLanguageModelC"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ProvideLanguageModelChatResponseOptions\"></a><span class=\"code-item\" id=5080>ProvideLanguageModelC."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-463.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-465.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ProvideLanguageModelChatResponseOptions"></a><span class="code-item" id=5080>ProvideLanguageModelC.

## <a name="ProvideLanguageModelChatResponseOptions"></a><span class="code-item" id=5080>ProvideLanguageModelChatResponseOptions</span>

<div class="comment"><p>The provider version of <a href="#LanguageModelChatRequestOptions">LanguageModelChatRequestOptions</a></p>
</div>

#### Properties

<a name="ProvideLanguageModelChatResponseOptions.modelOptions"></a><span class="ts" id=5081 data-target="#details-5081" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">modelOptions</span><span>?</span><span>: </span></span>
<div class="details collapse" id="details-5081">
<div class="comment"><p>A set of options that control the behavior of the language model. These options are specific to the language model.</p>
</div>
</div>

<a name="ProvideLanguageModelChatResponseOptions.toolMode"></a><span class="ts" id=5086 data-target="#details-5086" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">toolMode</span><span>: </span><a class="type-ref" href="#LanguageModelChatToolMode">LanguageModelChatToolMode</a></span>
<div class="details collapse" id="details-5086">
<div class="comment"><p>The tool-selecting mode to use. The provider must implement respecting this.</p>
</div>
</div>

## <a name="ProvideLanguageModelChatResponseOptions"></a><span class="code-item" id=5080>ProvideLanguageModelChatResponseOptions</span> (cont. 1)

<a name="ProvideLanguageModelChatResponseOptions.tools"></a><span class="ts" id=5085 data-target="#details-5085" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tools</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#LanguageModelChatTool">LanguageModelChatTool</a>[]</span>
<div class="details collapse" id="details-5085">
<div class="comment"><p>An optional list of tools that are available to the language model. These could be registered tools available via
<a href="#lm.tools">lm.tools</a>, or private tools that are just implemented within the calling extension.</p>
<p>If the LLM requests to call one of these tools, it will return a <a href="#LanguageModelToolCallPart">LanguageModelToolCallPart</a> in
<a href="#LanguageModelChatResponse.stream">LanguageModelChatResponse.stream</a>. It&#39;s the caller&#39;s responsibility to invoke the tool. If it&#39;s a tool
registered in <a href="#lm.tools">lm.tools</a>, that means calling <a href="#lm.invokeTool">lm.invokeTool</a>.</p>
<p>Then, the tool result can be provided to the LLM by creating an Assistant-type <a href="#LanguageModelChatMessage">LanguageModelChatMessage</a> with a
<a href="#LanguageModelToolCallPart">LanguageModelToolCallPart</a>, followed by a User-type message with a <a href="#LanguageModelToolResultPart">LanguageModelToolResultPart</a>.</p>
</div>
</div>
