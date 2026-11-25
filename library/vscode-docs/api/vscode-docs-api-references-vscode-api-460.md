---
title: "VS Code API: <a name=\"Position\"></a><span class=\"code-item\" id=52>Position</span> (cont. 11)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Position\"></a><span class=\"code-item\" id=52>Position</span> (cont. 11)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-459.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-461.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Position"></a><span class="code-item" id=52>Position</span> (cont. 11).

## <a name="Position"></a><span class="code-item" id=52>Position</span> (cont. 11)

<a name="Position.with"></a><span class="ts" id=90 data-target="#details-90" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">with</span><span>(</span><span class="ident">change</span><span>: </span>{character: <span class="type-intrinsic">number</span>, line: <span class="type-intrinsic">number</span>}<span>)</span><span>: </span><a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-90">
<div class="comment"><p>Derived a new position from this position.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">change</span><span>: </span>{character: <span class="type-intrinsic">number</span>, line: <span class="type-intrinsic">number</span>}</td><td><div class="comment"><p>An object that describes a change to this position.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position that reflects the given change. Will return <code>this</code> position if the change
is not changing anything.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="PreparedToolInvocation"></a><span class="code-item" id=5246>PreparedToolInvocation</span>

<div class="comment"><p>The result of a call to <a href="#LanguageModelTool.prepareInvocation">LanguageModelTool.prepareInvocation</a>.</p>
</div>

#### Properties

<a name="PreparedToolInvocation.confirmationMessages"></a><span class="ts" id=5248 data-target="#details-5248" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">confirmationMessages</span><span>?</span><span>: </span><a class="type-ref" href="#LanguageModelToolConfirmationMessages">LanguageModelToolConfirmationMessages</a></span>
<div class="details collapse" id="details-5248">
<div class="comment"><p>The presence of this property indicates that the user should be asked to confirm before running the tool. The user
should be asked for confirmation for any tool that has a side-effect or may potentially be dangerous.</p>
</div>
</div>

<a name="PreparedToolInvocation.invocationMessage"></a><span class="ts" id=5247 data-target="#details-5247" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">invocationMessage</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-5247">
<div class="comment"><p>A customized progress message to show while the tool runs.</p>
</div>
</div>

## <a name="PrepareLanguageModelChatModelOptions"></a><span class="code-item" id=5125>PrepareLanguageModelChatModelOptions</span>

<div class="comment"><p>The list of options passed into <a href="#LanguageModelChatProvider.provideLanguageModelChatInformation">LanguageModelChatProvider.provideLanguageModelChatInformation</a></p>
</div>

#### Properties

<a name="PrepareLanguageModelChatModelOptions.silent"></a><span class="ts" id=5126 data-target="#details-5126" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">silent</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-5126">
<div class="comment"><p>Whether or not the user should be prompted via some UI flow, or if models should be attempted to be resolved silently.
If silent is true, all models may not be resolved due to lack of info such as API keys.</p>
</div>
</div>
