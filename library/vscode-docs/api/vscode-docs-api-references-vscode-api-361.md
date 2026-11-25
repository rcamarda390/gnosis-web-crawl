---
title: "VS Code API: <a name=\"LanguageModelAccessInformation\"></a><span class=\"code-item\" id=5151>LanguageModelAccessInformation"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelAccessInformation\"></a><span class=\"code-item\" id=5151>LanguageModelAccessInformation."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-360.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-362.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelAccessInformation"></a><span class="code-item" id=5151>LanguageModelAccessInformation.

## <a name="LanguageModelAccessInformation"></a><span class="code-item" id=5151>LanguageModelAccessInformation</span>

<div class="comment"><p>Represents extension specific information about the access to language models.</p>
</div>

#### Events

<a name="LanguageModelAccessInformation.onDidChange"></a><span class="ts" id=5152 data-target="#details-5152" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChange</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-5152">
<div class="comment"><p>An event that fires when access information changes.</p>
</div>
</div>

#### Methods

<a name="LanguageModelAccessInformation.canSendRequest"></a><span class="ts" id=5154 data-target="#details-5154" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">canSendRequest</span><span>(</span><span class="ident">chat</span><span>: </span><a class="type-ref" href="#LanguageModelChat">LanguageModelChat</a><span>)</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-5154">
<div class="comment"><p>Checks if a request can be made to a language model.</p>
<p><em>Note</em> that calling this function will not trigger a consent UI but just checks for a persisted state.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">chat</span><span>: </span><a class="type-ref" href="#LanguageModelChat">LanguageModelChat</a></td><td><div class="comment"><p>A language model chat object.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p><code>true</code> if a request can be made, <code>false</code> if not, <code>undefined</code> if the language
model does not exist or consent hasn&#39;t been asked for.</p>
</div></td></tr>
</table>
</div>
</div>
