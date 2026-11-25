---
title: "VS Code API: <a name=\"OnEnterRule\"></a><span class=\"code-item\" id=1660>OnEnterRule</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"OnEnterRule\"></a><span class=\"code-item\" id=1660>OnEnterRule</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-448.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-450.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="OnEnterRule"></a><span class="code-item" id=1660>OnEnterRule</span>.

## <a name="OnEnterRule"></a><span class="code-item" id=1660>OnEnterRule</span>

<div class="comment"><p>Describes a rule to be evaluated when pressing Enter.</p>
</div>

#### Properties

<a name="OnEnterRule.action"></a><span class="ts" id=1664 data-target="#details-1664" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">action</span><span>: </span><a class="type-ref" href="#EnterAction">EnterAction</a></span>
<div class="details collapse" id="details-1664">
<div class="comment"><p>The action to execute.</p>
</div>
</div>

<a name="OnEnterRule.afterText"></a><span class="ts" id=1662 data-target="#details-1662" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">afterText</span><span>?</span><span>: </span><span class="type-ref-ts">RegExp</span></span>
<div class="details collapse" id="details-1662">
<div class="comment"><p>This rule will only execute if the text after the cursor matches this regular expression.</p>
</div>
</div>

<a name="OnEnterRule.beforeText"></a><span class="ts" id=1661 data-target="#details-1661" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">beforeText</span><span>: </span><span class="type-ref-ts">RegExp</span></span>
<div class="details collapse" id="details-1661">
<div class="comment"><p>This rule will only execute if the text before the cursor matches this regular expression.</p>
</div>
</div>

<a name="OnEnterRule.previousLineText"></a><span class="ts" id=1663 data-target="#details-1663" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">previousLineText</span><span>?</span><span>: </span><span class="type-ref-ts">RegExp</span></span>
<div class="details collapse" id="details-1663">
<div class="comment"><p>This rule will only execute if the text above the current line matches this regular expression.</p>
</div>
</div>

## <a name="OnTypeFormattingEditProvider"></a><span class="code-item" id=1178>OnTypeFormattingEditProvider</span>

<div class="comment"><p>The document formatting provider interface defines the contract between extensions and
the formatting-feature.</p>
</div>

#### Methods

## <a name="OnTypeFormattingEditProvider"></a><span class="code-item" id=1178>OnTypeFormattingEditProvider</span> (cont. 1)

<a name="OnTypeFormattingEditProvider.provideOnTypeFormattingEdits"></a><span class="ts" id=1180 data-target="#details-1180" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideOnTypeFormattingEdits</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">ch</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">options</span><span>: </span><a class="type-ref" href="#FormattingOptions">FormattingOptions</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TextEdit">TextEdit</a>[]&gt;</span>
<div class="details collapse" id="details-1180">
<div class="comment"><p>Provide formatting edits after a character has been typed.</p>
<p>The given position and character should hint to the provider
what range the position to expand to, like find the matching <code>{</code>
when <code>}</code> has been entered.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The position at which the command was invoked.</p>
</div></td></tr>
