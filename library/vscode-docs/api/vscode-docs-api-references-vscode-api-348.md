---
title: "VS Code API: <a name=\"InlineCompletionTriggerKind\"></a><span class=\"code-item\" id=1330>InlineCompletionTriggerKind</span"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InlineCompletionTriggerKind\"></a><span class=\"code-item\" id=1330>InlineCompletionTriggerKind</span."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-347.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-349.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InlineCompletionTriggerKind"></a><span class="code-item" id=1330>InlineCompletionTriggerKind</span.

## <a name="InlineCompletionTriggerKind"></a><span class="code-item" id=1330>InlineCompletionTriggerKind</span>

<div class="comment"><p>Describes how an <a href="#InlineCompletionItemProvider">inline completion provider</a> was triggered.</p>
</div>

#### Enumeration Members

<a name="InlineCompletionTriggerKind.Invoke"></a><span class="ts" id=1331 data-target="#details-1331" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Invoke</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-1331">
<div class="comment"><p>Completion was triggered explicitly by a user gesture.
Return multiple completion items to enable cycling through them.</p>
</div>
</div>

<a name="InlineCompletionTriggerKind.Automatic"></a><span class="ts" id=1332 data-target="#details-1332" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Automatic</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1332">
<div class="comment"><p>Completion was triggered automatically while editing.
It is sufficient to return a single completion item in this case.</p>
</div>
</div>

## <a name="InlineValue"></a><span class="code-item" id=775>InlineValue</span>

<div class="comment"><p>Inline value information can be provided by different means:</p>
<ul>
<li>directly as a text value (class InlineValueText).</li>
<li>as a name to use for a variable lookup (class InlineValueVariableLookup)</li>
<li>as an evaluatable expression (class InlineValueEvaluatableExpression)
The InlineValue types combines all inline value types into one type.</li>
</ul>
</div>

<a name="InlineValue"></a><span class="ts" id=775 data-target="#details-775" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">InlineValue</span><span>: </span><a class="type-ref" href="#InlineValueText">InlineValueText</a> &#124; <a class="type-ref" href="#InlineValueVariableLookup">InlineValueVariableLookup</a> &#124; <a class="type-ref" href="#InlineValueEvaluatableExpression">InlineValueEvaluatableExpression</a></span>

## <a name="InlineValueContext"></a><span class="code-item" id=776>InlineValueContext</span>

<div class="comment"><p>A value-object that contains contextual information when requesting inline values from a InlineValuesProvider.</p>
</div>

#### Properties

<a name="InlineValueContext.frameId"></a><span class="ts" id=777 data-target="#details-777" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">frameId</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-777">
<div class="comment"><p>The stack frame (as a DAP Id) where the execution has stopped.</p>
</div>
</div>

<a name="InlineValueContext.stoppedLocation"></a><span class="ts" id=778 data-target="#details-778" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">stoppedLocation</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-778">
<div class="comment"><p>The document range where execution has stopped.
Typically the end position of the range denotes the line where the inline values are shown.</p>
</div>
</div>
