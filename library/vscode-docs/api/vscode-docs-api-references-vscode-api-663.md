---
title: "VS Code API: <a name=\"TimelineProvider\"></a><span class=\"code-item\" id=3373>TimelineProvider</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TimelineProvider\"></a><span class=\"code-item\" id=3373>TimelineProvider</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-662.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-664.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TimelineProvider"></a><span class="code-item" id=3373>TimelineProvider</span> (cont. 1).

## <a name="TimelineProvider"></a><span class="code-item" id=3373>TimelineProvider</span> (cont. 1)

<a name="TimelineProvider.provideTimeline"></a><span class="ts" id=3376 data-target="#details-3376" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideTimeline</span><span>(</span><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a>, <span class="ident">options</span><span>: </span><a class="type-ref" href="#TimelineOptions">TimelineOptions</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Timeline">Timeline</a>&gt;</span>
<div class="details collapse" id="details-3376">
<div class="comment"><p>Provide <a href="#TimelineItem">timeline items</a> for a file or folder.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The <a href="#Uri">Uri</a> of the file or folder to provide the timeline for.</p>
</div></td></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#TimelineOptions">TimelineOptions</a></td><td><div class="comment"><p>Options for this request.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Timeline">Timeline</a>&gt;</td><td><div class="comment"><p>A <a href="#Timeline">Timeline</a> or a thenable that resolves to such. The lack of a result can be

## <a name="TimelineProvider"></a><span class="code-item" id=3373>TimelineProvider</span> (cont. 2)

signaled by returning <code>undefined</code> or <code>null</code>.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TimelineTriggerKind"></a><span class="code-item" id=3366>TimelineTriggerKind</span>

<div class="comment"><p>The reason a timeline is requested.</p>
</div>

#### Enumeration Members

<a name="TimelineTriggerKind.Invoke"></a><span class="ts" id=3367 data-target="#details-3367" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Invoke</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-3367">
<div class="comment"><p>The user explicitly refreshed the timeline. Providers that cache results should fetch fresh data.</p>
</div>
</div>

<a name="TimelineTriggerKind.Automatic"></a><span class="ts" id=3368 data-target="#details-3368" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Automatic</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-3368">
<div class="comment"><p>The timeline was requested automatically, for example because the active editor changed,
the provider signaled a change, or the user loaded more items.</p>
</div>
</div>

## <a name="TreeCheckboxChangeEvent"></a><span class="code-item" id=2964>TreeCheckboxChangeEvent&lt;T&gt;</span>

<div class="comment"><p>An event describing the change in a tree item&#39;s checkbox state.</p>
</div>

#### Properties

<a name="TreeCheckboxChangeEvent.items"></a><span class="ts" id=2966 data-target="#details-2966" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">items</span><span>: </span>ReadonlyArray&lt;[<span class="type-ref">T</span>, <a class="type-ref" href="#TreeItemCheckboxState">TreeItemCheckboxState</a>]&gt;</span>
<div class="details collapse" id="details-2966">
<div class="comment"><p>The items that were checked or unchecked.</p>
</div>
</div>
