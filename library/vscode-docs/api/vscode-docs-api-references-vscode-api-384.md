---
title: "VS Code API: <a name=\"LanguageModelToolConfirmationMessages\"></a><span class=\"code-item\" id=5243>LanguageModelToolConfir"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelToolConfirmationMessages\"></a><span class=\"code-item\" id=5243>LanguageModelToolConfir."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-383.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-385.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelToolConfirmationMessages"></a><span class="code-item" id=5243>LanguageModelToolConfir.

## <a name="LanguageModelToolConfirmationMessages"></a><span class="code-item" id=5243>LanguageModelToolConfirmationMessages</span>

<div class="comment"><p>When this is returned in <a href="#PreparedToolInvocation">PreparedToolInvocation</a>, the user will be asked to confirm before running the tool. These
messages will be shown with buttons that say &quot;Continue&quot; and &quot;Cancel&quot;.</p>
</div>

#### Properties

<a name="LanguageModelToolConfirmationMessages.message"></a><span class="ts" id=5245 data-target="#details-5245" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">message</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-5245">
<div class="comment"><p>The body of the confirmation message.</p>
</div>
</div>

<a name="LanguageModelToolConfirmationMessages.title"></a><span class="ts" id=5244 data-target="#details-5244" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5244">
<div class="comment"><p>The title of the confirmation message.</p>
</div>
</div>

## <a name="LanguageModelToolInformation"></a><span class="code-item" id=5225>LanguageModelToolInformation</span>

<div class="comment"><p>Information about a registered tool available in <a href="#lm.tools">lm.tools</a>.</p>
</div>

#### Properties

<a name="LanguageModelToolInformation.description"></a><span class="ts" id=5227 data-target="#details-5227" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">description</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5227">
<div class="comment"><p>A description of this tool that may be passed to a language model.</p>
</div>
</div>

<a name="LanguageModelToolInformation.inputSchema"></a><span class="ts" id=5228 data-target="#details-5228" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">inputSchema</span><span>: </span><span class="type-intrinsic">object</span></span>
<div class="details collapse" id="details-5228">
<div class="comment"><p>A JSON schema for the input this tool accepts.</p>
</div>
</div>

<a name="LanguageModelToolInformation.name"></a><span class="ts" id=5226 data-target="#details-5226" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5226">
<div class="comment"><p>A unique name for the tool.</p>
</div>
</div>

<a name="LanguageModelToolInformation.tags"></a><span class="ts" id=5229 data-target="#details-5229" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tags</span><span>: </span>readonly <span class="type-intrinsic">string</span>[]</span>
<div class="details collapse" id="details-5229">
<div class="comment"><p>A set of tags, declared by the tool, that roughly describe the tool&#39;s capabilities. A tool user may use these to filter
the set of tools to just ones that are relevant for the task at hand.</p>
</div>
</div>
