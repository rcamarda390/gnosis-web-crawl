---
title: "VS Code API: <a name=\"CompletionTriggerKind\"></a><span class=\"code-item\" id=1293>CompletionTriggerKind</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CompletionTriggerKind\"></a><span class=\"code-item\" id=1293>CompletionTriggerKind</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-197.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-199.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CompletionTriggerKind"></a><span class="code-item" id=1293>CompletionTriggerKind</span>.

## <a name="CompletionTriggerKind"></a><span class="code-item" id=1293>CompletionTriggerKind</span>

<div class="comment"><p>How a <a href="#CompletionItemProvider">completion provider</a> was triggered</p>
</div>

#### Enumeration Members

<a name="CompletionTriggerKind.Invoke"></a><span class="ts" id=1294 data-target="#details-1294" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Invoke</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-1294">
<div class="comment"><p>Completion was triggered normally.</p>
</div>
</div>

<a name="CompletionTriggerKind.TriggerCharacter"></a><span class="ts" id=1295 data-target="#details-1295" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TriggerCharacter</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1295">
<div class="comment"><p>Completion was triggered by a trigger character.</p>
</div>
</div>

<a name="CompletionTriggerKind.TriggerForIncompleteCompletions"></a><span class="ts" id=1296 data-target="#details-1296" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TriggerForIncompleteCompletions</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-1296">
<div class="comment"><p>Completion was re-triggered as current completion list is incomplete</p>
</div>
</div>

## <a name="ConfigurationChangeEvent"></a><span class="code-item" id=3543>ConfigurationChangeEvent</span>

<div class="comment"><p>An event describing the change in Configuration</p>
</div>

#### Methods

<a name="ConfigurationChangeEvent.affectsConfiguration"></a><span class="ts" id=3545 data-target="#details-3545" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">affectsConfiguration</span><span>(</span><span class="ident">section</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">scope</span><span>?</span><span>: </span><a class="type-ref" href="#ConfigurationScope">ConfigurationScope</a><span>)</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3545">
<div class="comment"><p>Checks if the given section has changed.
If scope is provided, checks if the section has changed for resources under the given scope.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">section</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Configuration name, supports <em>dotted</em> names.</p>
</div></td></tr>
<tr><td><span class="ident">scope</span><span>?</span><span>: </span><a class="type-ref" href="#ConfigurationScope">ConfigurationScope</a></td><td><div class="comment"><p>A scope in which to check.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p><code>true</code> if the given section has changed.</p>
</div></td></tr>
</table>
</div>
</div>
