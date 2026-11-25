---
title: "VS Code API: <a name=\"WebviewPortMapping\"></a><span class=\"code-item\" id=2424>WebviewPortMapping</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WebviewPortMapping\"></a><span class=\"code-item\" id=2424>WebviewPortMapping</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-703.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-705.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WebviewPortMapping"></a><span class="code-item" id=2424>WebviewPortMapping</span>.

## <a name="WebviewPortMapping"></a><span class="code-item" id=2424>WebviewPortMapping</span>

<div class="comment"><p>Defines a port mapping used for localhost inside the webview.</p>
</div>

#### Properties

<a name="WebviewPortMapping.extensionHostPort"></a><span class="ts" id=2426 data-target="#details-2426" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">extensionHostPort</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-2426">
<div class="comment"><p>Destination port. The <code>webviewPort</code> is resolved to this port.</p>
</div>
</div>

<a name="WebviewPortMapping.webviewPort"></a><span class="ts" id=2425 data-target="#details-2425" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">webviewPort</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-2425">
<div class="comment"><p>Localhost port to remap inside the webview.</p>
</div>
</div>

## <a name="WebviewView"></a><span class="code-item" id=2472>WebviewView</span>

<div class="comment"><p>A webview based view.</p>
</div>

#### Events

<a name="WebviewView.onDidChangeVisibility"></a><span class="ts" id=2480 data-target="#details-2480" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeVisibility</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2480">
<div class="comment"><p>Event fired when the visibility of the view changes.</p>
<p>Actions that trigger a visibility change:</p>
<ul>
<li>The view is collapsed or expanded.</li>
<li>The user switches to a different view group in the sidebar or panel.</li>
</ul>
<p>Note that hiding a view using the context menu instead disposes of the view and fires <code>onDidDispose</code>.</p>
</div>
</div>

<a name="WebviewView.onDidDispose"></a><span class="ts" id=2478 data-target="#details-2478" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidDispose</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2478">
<div class="comment"><p>Event fired when the view is disposed.</p>
<p>Views are disposed when they are explicitly hidden by a user (this happens when a user
right clicks in a view and unchecks the webview view).</p>
<p>Trying to use the view after it has been disposed throws an exception.</p>
</div>
</div>

#### Properties
