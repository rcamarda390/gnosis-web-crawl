---
title: "VS Code API: lm (cont. 7)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: lm (cont. 7)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-60.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-62.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: lm (cont. 7).

## lm (cont. 7)

<a name="lm.registerTool"></a><span class="ts" id=5132 data-target="#details-5132" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerTool</span><span>&lt;</span>T<span>&gt;</span><span>(</span><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">tool</span><span>: </span><a class="type-ref" href="#LanguageModelTool&amp;lt;T&amp;gt;">LanguageModelTool</a>&lt;<span class="type-ref">T</span>&gt;<span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-5132">
<div class="comment"><p>Register a LanguageModelTool. The tool must also be registered in the package.json <code>languageModelTools</code> contribution
point. A registered tool is available in the <a href="#lm.tools">lm.tools</a> list for any extension to see. But in order for it to
be seen by a language model, it must be passed in the list of available tools in <a href="#LanguageModelChatRequestOptions.tools">LanguageModelChatRequestOptions.tools</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"></div></td></tr>
<tr><td><span class="ident">tool</span><span>: </span><a class="type-ref" href="#LanguageModelTool&amp;lt;T&amp;gt;">LanguageModelTool</a>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters the tool when disposed.</p>
</div></td></tr>
</table>
</div>
</div>

## lm (cont. 8)

<a name="lm.selectChatModels"></a><span class="ts" id=5129 data-target="#details-5129" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selectChatModels</span><span>(</span><span class="ident">selector</span><span>?</span><span>: </span><a class="type-ref" href="#LanguageModelChatSelector">LanguageModelChatSelector</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#LanguageModelChat">LanguageModelChat</a>[]&gt;</span>
<div class="details collapse" id="details-5129">
<div class="comment"><p>Select chat models by a <a href="#LanguageModelChatSelector">selector</a>. This can yield multiple or no chat models and
extensions must handle these cases, esp. when no chat model exists, gracefully.</p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> models</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#C586C0;--shiki-light:#AF00DB">await</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080"> vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">lm</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">selectChatModels</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">({ </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">family:</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515"> 'gpt-3.5-turbo'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> });</span></span>
