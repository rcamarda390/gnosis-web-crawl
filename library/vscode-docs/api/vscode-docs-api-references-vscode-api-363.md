---
title: "VS Code API: <a name=\"LanguageModelChat\"></a><span class=\"code-item\" id=5001>LanguageModelChat</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LanguageModelChat\"></a><span class=\"code-item\" id=5001>LanguageModelChat</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-362.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-364.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LanguageModelChat"></a><span class="code-item" id=5001>LanguageModelChat</span> (cont. 2).

## <a name="LanguageModelChat"></a><span class="code-item" id=5001>LanguageModelChat</span> (cont. 2)

<a name="LanguageModelChat.countTokens"></a><span class="ts" id=5014 data-target="#details-5014" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">countTokens</span><span>(</span><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#LanguageModelChatMessage">LanguageModelChatMessage</a>, <span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">number</span>&gt;</span>
<div class="details collapse" id="details-5014">
<div class="comment"><p>Count the number of tokens in a message using the model specific tokenizer-logic.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#LanguageModelChatMessage">LanguageModelChatMessage</a></td><td><div class="comment"><p>A string or a message instance.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>Optional cancellation token.  See <a href="#CancellationTokenSource">CancellationTokenSource</a> for how to create one.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">number</span>&gt;</td><td><div class="comment"><p>A thenable that resolves to the number of tokens.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="LanguageModelChat"></a><span class="code-item" id=5001>LanguageModelChat</span> (cont. 3)

<a name="LanguageModelChat.sendRequest"></a><span class="ts" id=5009 data-target="#details-5009" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">sendRequest</span><span>(</span><span class="ident">messages</span><span>: </span><a class="type-ref" href="#LanguageModelChatMessage">LanguageModelChatMessage</a>[], <span class="ident">options</span><span>?</span><span>: </span><a class="type-ref" href="#LanguageModelChatRequestOptions">LanguageModelChatRequestOptions</a>, <span class="ident">token</span><span>?</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#LanguageModelChatResponse">LanguageModelChatResponse</a>&gt;</span>
<div class="details collapse" id="details-5009">
<div class="comment"><p>Make a chat request using a language model.</p>
<p><em>Note</em> that language model use may be subject to access restrictions and user consent. Calling this function
for the first time (for an extension) will show a consent dialog to the user and because of that this function
must <em>only be called in response to a user action!</em> Extensions can use <a href="#LanguageModelAccessInformation.canSendRequest">LanguageModelAccessInformation.canSendRequest</a>
to check if they have the necessary permissions to make a request.</p>
<p>This function will return a rejected promise if making a request to the language model is not
possible. Reasons for this can be:</p>
<ul>
<li>user consent not given, see <a href="#LanguageModelError.NoPermissions"><code>NoPermissions</code></a></li>
<li>model does not exist anymore, see <a href="#LanguageModelError.NotFound"><code>NotFound</code></a></li>
<li>quota limits exceeded, see <a href="#LanguageModelError.Blocked"><code>Blocked</code></a></li>
