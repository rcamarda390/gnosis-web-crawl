---
title: "VS Code API: <a name=\"ChatFollowupProvider\"></a><span class=\"code-item\" id=4875>ChatFollowupProvider</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ChatFollowupProvider\"></a><span class=\"code-item\" id=4875>ChatFollowupProvider</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-147.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-149.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ChatFollowupProvider"></a><span class="code-item" id=4875>ChatFollowupProvider</span> (cont. 1).

## <a name="ChatFollowupProvider"></a><span class="code-item" id=4875>ChatFollowupProvider</span> (cont. 1)

<a name="ChatFollowupProvider.provideFollowups"></a><span class="ts" id=4877 data-target="#details-4877" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideFollowups</span><span>(</span><span class="ident">result</span><span>: </span><a class="type-ref" href="#ChatResult">ChatResult</a>, <span class="ident">context</span><span>: </span><a class="type-ref" href="#ChatContext">ChatContext</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#ChatFollowup">ChatFollowup</a>[]&gt;</span>
<div class="details collapse" id="details-4877">
<div class="comment"><p>Provide followups for the given result.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">result</span><span>: </span><a class="type-ref" href="#ChatResult">ChatResult</a></td><td><div class="comment"><p>This object has the same properties as the result returned from the participant callback, including <code>metadata</code>, but is not the same instance.</p>
</div></td></tr>
<tr><td><span class="ident">context</span><span>: </span><a class="type-ref" href="#ChatContext">ChatContext</a></td><td><div class="comment"><p>Extra context passed to a participant.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#ChatFollowup">ChatFollowup</a>[]&gt;</td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="ChatLanguageModelToolReference"></a><span class="code-item" id=5249>ChatLanguageModelToolReference</span>

<div class="comment"><p>A reference to a tool that the user manually attached to their request, either using the <code>#</code>-syntax inline, or as an
attachment via the paperclip button.</p>
</div>

#### Properties

<a name="ChatLanguageModelToolReference.name"></a><span class="ts" id=5250 data-target="#details-5250" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-5250">
<div class="comment"><p>The tool name. Refers to a tool listed in <a href="#lm.tools">lm.tools</a>.</p>
</div>
</div>

<a name="ChatLanguageModelToolReference.range"></a><span class="ts" id=5251 data-target="#details-5251" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>?</span><span>: </span>[start: <span class="type-intrinsic">number</span>, end: <span class="type-intrinsic">number</span>]</span>
<div class="details collapse" id="details-5251">
<div class="comment"><p>The start and end index of the reference in the <a href="#ChatRequest.prompt">prompt</a>. When undefined, the reference was
not part of the prompt text.</p>
<p><em>Note</em> that the indices take the leading <code>#</code>-character into account which means they can be used to modify the prompt
as-is.</p>
</div>
</div>
