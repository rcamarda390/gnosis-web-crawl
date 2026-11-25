---
title: "VS Code API: <a name=\"LanguageModelChatRequestOptions\"></a><span class=\"code-item\" id=5036>LanguageModelChatRequestOptio"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelChatRequestOptions\"></a><span class=\"code-item\" id=5036>LanguageModelChatRequestOptio."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-371.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-373.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelChatRequestOptions"></a><span class="code-item" id=5036>LanguageModelChatRequestOptio.

## <a name="LanguageModelChatRequestOptions"></a><span class="code-item" id=5036>LanguageModelChatRequestOptions</span> (cont. 1)

<a name="LanguageModelChatRequestOptions.tools"></a><span class="ts" id=5042 data-target="#details-5042" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tools</span><span>?</span><span>: </span><a class="type-ref" href="#LanguageModelChatTool">LanguageModelChatTool</a>[]</span>
<div class="details collapse" id="details-5042">
<div class="comment"><p>An optional list of tools that are available to the language model. These could be registered tools available via
<a href="#lm.tools">lm.tools</a>, or private tools that are just implemented within the calling extension.</p>
<p>If the LLM requests to call one of these tools, it will return a <a href="#LanguageModelToolCallPart">LanguageModelToolCallPart</a> in
<a href="#LanguageModelChatResponse.stream">LanguageModelChatResponse.stream</a>. It&#39;s the caller&#39;s responsibility to invoke the tool. If it&#39;s a tool
registered in <a href="#lm.tools">lm.tools</a>, that means calling <a href="#lm.invokeTool">lm.invokeTool</a>.</p>
<p>Then, the tool result can be provided to the LLM by creating an Assistant-type <a href="#LanguageModelChatMessage">LanguageModelChatMessage</a> with a
<a href="#LanguageModelToolCallPart">LanguageModelToolCallPart</a>, followed by a User-type message with a <a href="#LanguageModelToolResultPart">LanguageModelToolResultPart</a>.</p>
</div>
</div>

## <a name="LanguageModelChatResponse"></a><span class="code-item" id=4998>LanguageModelChatResponse</span>

<div class="comment"><p>Represents a language model response.</p>
<p><em>See also</em>
<a href="#ChatRequest">ChatRequest</a></p>
</div>

#### Properties

<a name="LanguageModelChatResponse.stream"></a><span class="ts" id=4999 data-target="#details-4999" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">stream</span><span>: </span><span class="type-ref-ts">AsyncIterable</span>&lt;<span class="type-intrinsic">unknown</span>&gt;</span>
<div class="details collapse" id="details-4999">
<div class="comment"><p>An async iterable that is a stream of text and tool-call parts forming the overall response. A
<a href="#LanguageModelTextPart">LanguageModelTextPart</a> is part of the assistant&#39;s response to be shown to the user. A
<a href="#LanguageModelToolCallPart">LanguageModelToolCallPart</a> is a request from the language model to call a tool. The latter will
only be returned if tools were passed in the request via <a href="#LanguageModelChatRequestOptions.tools">LanguageModelChatRequestOptions.tools</a>. The
<code>unknown</code>-type is used as a placeholder for future parts, like image data parts.</p>
<p><em>Note</em> that this stream will error when during data receiving an error occurs. Consumers of the stream should handle
the errors accordingly.</p>
<p>To cancel the stream, the consumer can <a href="#CancellationTokenSource.cancel">cancel</a> the token that was used to make
the request or break from the for-loop.</p>
<p><strong>Example</strong></p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#C586C0;--shiki-light:#AF00DB">try</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> {</span></span>
<span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">  // consume stream</span></span>
