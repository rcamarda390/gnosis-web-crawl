---
title: "VS Code API: <a name=\"WebviewView\"></a><span class=\"code-item\" id=2472>WebviewView</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WebviewView\"></a><span class=\"code-item\" id=2472>WebviewView</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-704.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-706.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WebviewView"></a><span class="code-item" id=2472>WebviewView</span> (cont. 1).

## <a name="WebviewView"></a><span class="code-item" id=2472>WebviewView</span> (cont. 1)

<a name="WebviewView.badge"></a><span class="ts" id=2477 data-target="#details-2477" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">badge</span><span>?</span><span>: </span><a class="type-ref" href="#ViewBadge">ViewBadge</a></span>
<div class="details collapse" id="details-2477">
<div class="comment"><p>The badge to display for this webview view.
To remove the badge, set to undefined.</p>
</div>
</div>

<a name="WebviewView.description"></a><span class="ts" id=2476 data-target="#details-2476" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">description</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2476">
<div class="comment"><p>Human-readable string which is rendered less prominently in the title.</p>
</div>
</div>

<a name="WebviewView.title"></a><span class="ts" id=2475 data-target="#details-2475" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2475">
<div class="comment"><p>View title displayed in the UI.</p>
<p>The view title is initially taken from the extension <code>package.json</code> contribution.</p>
</div>
</div>

<a name="WebviewView.viewType"></a><span class="ts" id=2473 data-target="#details-2473" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">viewType</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2473">
<div class="comment"><p>Identifies the type of the webview view, such as <code>&#39;hexEditor.dataView&#39;</code>.</p>
</div>
</div>

## <a name="WebviewView"></a><span class="code-item" id=2472>WebviewView</span> (cont. 2)

<a name="WebviewView.visible"></a><span class="ts" id=2479 data-target="#details-2479" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">visible</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2479">
<div class="comment"><p>Tracks if the webview is currently visible.</p>
<p>Views are visible when they are on the screen and expanded.</p>
</div>
</div>

<a name="WebviewView.webview"></a><span class="ts" id=2474 data-target="#details-2474" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">webview</span><span>: </span><a class="type-ref" href="#Webview">Webview</a></span>
<div class="details collapse" id="details-2474">
<div class="comment"><p>The underlying webview for the view.</p>
</div>
</div>

#### Methods

<a name="WebviewView.show"></a><span class="ts" id=2482 data-target="#details-2482" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">show</span><span>(</span><span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-2482">
<div class="comment"><p>Reveal the view in the UI.</p>
<p>If the view is collapsed, this will expand it.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>When <code>true</code> the view will not take focus.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
