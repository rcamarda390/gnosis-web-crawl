---
title: "VS Code API: <a name=\"LanguageModelChatResponse\"></a><span class=\"code-item\" id=4998>LanguageModelChatResponse</span> (c"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelChatResponse\"></a><span class=\"code-item\" id=4998>LanguageModelChatResponse</span> (c."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-373.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-375.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelChatResponse"></a><span class="code-item" id=4998>LanguageModelChatResponse</span> (c.

## <a name="LanguageModelChatResponse"></a><span class="code-item" id=4998>LanguageModelChatResponse</span> (cont. 3)

<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">  console</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">error</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">e</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">);</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">}</span></span>
<span class="line"></span></code></pre>
</div>
</div>

<a name="LanguageModelChatResponse.text"></a><span class="ts" id=5000 data-target="#details-5000" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">text</span><span>: </span><span class="type-ref-ts">AsyncIterable</span>&lt;<span class="type-intrinsic">string</span>&gt;</span>
<div class="details collapse" id="details-5000">
<div class="comment"><p>This is equivalent to filtering everything except for text parts from a <a href="#LanguageModelChatResponse.stream">LanguageModelChatResponse.stream</a>.</p>
<p><em>See also</em>
<a href="#LanguageModelChatResponse.stream">LanguageModelChatResponse.stream</a></p>
</div>
</div>

## <a name="LanguageModelChatSelector"></a><span class="code-item" id=5017>LanguageModelChatSelector</span>

<div class="comment"><p>Describes how to select language models for chat requests.</p>
<p><em>See also</em>
<a href="#lm.selectChatModels">lm.selectChatModels</a></p>
</div>

#### Properties

<a name="LanguageModelChatSelector.family"></a><span class="ts" id=5019 data-target="#details-5019" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">family</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5019">
<div class="comment"><p>A family of language models.</p>
<p><em>See also</em>
<a href="#LanguageModelChat.family">LanguageModelChat.family</a></p>
</div>
</div>

<a name="LanguageModelChatSelector.id"></a><span class="ts" id=5021 data-target="#details-5021" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5021">
<div class="comment"><p>The identifier of a language model.</p>
<p><em>See also</em>
<a href="#LanguageModelChat.id">LanguageModelChat.id</a></p>
</div>
</div>

<a name="LanguageModelChatSelector.vendor"></a><span class="ts" id=5018 data-target="#details-5018" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">vendor</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5018">
<div class="comment"><p>A vendor of language models.</p>
<p><em>See also</em>
<a href="#LanguageModelChat.vendor">LanguageModelChat.vendor</a></p>
</div>
</div>

## <a name="LanguageModelChatSelector"></a><span class="code-item" id=5017>LanguageModelChatSelector</span> (cont. 1)

<a name="LanguageModelChatSelector.version"></a><span class="ts" id=5020 data-target="#details-5020" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">version</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5020">
<div class="comment"><p>The version of a language model.</p>
<p><em>See also</em>
<a href="#LanguageModelChat.version">LanguageModelChat.version</a></p>
</div>
</div>
