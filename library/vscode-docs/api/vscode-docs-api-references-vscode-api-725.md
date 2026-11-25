---
title: "VS Code API: <a name=\"WorkspaceTimelineProvider\"></a><span class=\"code-item\" id=3380>WorkspaceTimelineProvider</span> (c"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WorkspaceTimelineProvider\"></a><span class=\"code-item\" id=3380>WorkspaceTimelineProvider</span> (c."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-724.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-726.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WorkspaceTimelineProvider"></a><span class="code-item" id=3380>WorkspaceTimelineProvider</span> (c.

## <a name="WorkspaceTimelineProvider"></a><span class="code-item" id=3380>WorkspaceTimelineProvider</span> (cont. 1)

<a name="WorkspaceTimelineProvider.provideWorkspaceTimeline"></a><span class="ts" id=3383 data-target="#details-3383" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideWorkspaceTimeline</span><span>(</span><span class="ident">options</span><span>: </span><a class="type-ref" href="#TimelineOptions">TimelineOptions</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Timeline">Timeline</a>&gt;</span>
<div class="details collapse" id="details-3383">
<div class="comment"><p>Provide <a href="#TimelineItem">timeline items</a> for the whole workspace.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">options</span><span>: </span><a class="type-ref" href="#TimelineOptions">TimelineOptions</a></td><td><div class="comment"><p>Options for this request.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Timeline">Timeline</a>&gt;</td><td><div class="comment"><p>A <a href="#Timeline">Timeline</a> or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code> or <code>null</code>.</p>
</div></td></tr>
</table>
</div>
</div>

## API Patterns

These are some of the common patterns we use in the VS Code API.

## Promises

The VS Code API represents asynchronous operations with [promises](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise). From extensions, __any__ type of promise can be returned, like ES6, WinJS, A+, etc.

Being independent of a specific promise library is expressed in the API by the Thenable-type. Thenable represents the common denominator which is the [then](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Promise/then) method.

In most cases the use of promises is optional and when VS Code calls into an extension, it can handle the _result type_ as well as a Thenable of the _result type_. When the use of a promise is optional, the API indicates this by returning or-types.

```typescript
provideNumber(): number | Thenable<number>
```

## Cancellation Tokens

Often operations are started on volatile state which changes before operations can finish. For instance, computing IntelliSense starts and the user continues to type making the result of that operation obsolete.

APIs that are exposed to such behavior will get passed a CancellationToken on which you can check for cancellation (isCancellationRequested) or get notified when cancellation occurs (onCancellationRequested). The cancellation token is usually the last parameter of a function call and optional.

## Disposables

The VS Code API uses the [dispose pattern](https://en.wikipedia.org/wiki/Dispose_pattern) for resources that are obtained from VS Code. This applies to event listening, commands, interacting with the UI, and various language contributions.

For instance, the setStatusBarMessage(value: string) function returns a Disposable which upon calling dispose removes the message again.
