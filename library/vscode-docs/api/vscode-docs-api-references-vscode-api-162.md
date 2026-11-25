---
title: "VS Code API: <a name=\"ChatResult\"></a><span class=\"code-item\" id=4858>ChatResult</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ChatResult\"></a><span class=\"code-item\" id=4858>ChatResult</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-161.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-163.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ChatResult"></a><span class="code-item" id=4858>ChatResult</span>.

## <a name="ChatResult"></a><span class="code-item" id=4858>ChatResult</span>

<div class="comment"><p>The result of a chat request.</p>
</div>

#### Properties

<a name="ChatResult.errorDetails"></a><span class="ts" id=4859 data-target="#details-4859" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">errorDetails</span><span>?</span><span>: </span><a class="type-ref" href="#ChatErrorDetails">ChatErrorDetails</a></span>
<div class="details collapse" id="details-4859">
<div class="comment"><p>If the request resulted in an error, this property defines the error details.</p>
</div>
</div>

<a name="ChatResult.metadata"></a><span class="ts" id=4860 data-target="#details-4860" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">metadata</span><span>?</span><span>: </span></span>
<div class="details collapse" id="details-4860">
<div class="comment"><p>Arbitrary metadata for this result. Can be anything, but must be JSON-stringifyable.</p>
</div>
</div>

## <a name="ChatResultFeedback"></a><span class="code-item" id=4867>ChatResultFeedback</span>

<div class="comment"><p>Represents user feedback for a result.</p>
</div>

#### Properties

<a name="ChatResultFeedback.kind"></a><span class="ts" id=4869 data-target="#details-4869" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>: </span><a class="type-ref" href="#ChatResultFeedbackKind">ChatResultFeedbackKind</a></span>
<div class="details collapse" id="details-4869">
<div class="comment"><p>The kind of feedback that was received.</p>
</div>
</div>

<a name="ChatResultFeedback.result"></a><span class="ts" id=4868 data-target="#details-4868" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">result</span><span>: </span><a class="type-ref" href="#ChatResult">ChatResult</a></span>
<div class="details collapse" id="details-4868">
<div class="comment"><p>The ChatResult for which the user is providing feedback.
This object has the same properties as the result returned from the participant callback, including <code>metadata</code>, but is not the same instance.</p>
</div>
</div>

## <a name="ChatResultFeedbackKind"></a><span class="code-item" id=4864>ChatResultFeedbackKind</span>

<div class="comment"><p>Represents the type of user feedback received.</p>
</div>

#### Enumeration Members

<a name="ChatResultFeedbackKind.Unhelpful"></a><span class="ts" id=4865 data-target="#details-4865" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Unhelpful</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-4865">
<div class="comment"><p>The user marked the result as unhelpful.</p>
</div>
</div>

<a name="ChatResultFeedbackKind.Helpful"></a><span class="ts" id=4866 data-target="#details-4866" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Helpful</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-4866">
<div class="comment"><p>The user marked the result as helpful.</p>
</div>
</div>
