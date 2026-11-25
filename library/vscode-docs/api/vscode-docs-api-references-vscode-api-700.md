---
title: "VS Code API: <a name=\"WebviewPanel\"></a><span class=\"code-item\" id=2447>WebviewPanel</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WebviewPanel\"></a><span class=\"code-item\" id=2447>WebviewPanel</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-699.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-701.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WebviewPanel"></a><span class="code-item" id=2447>WebviewPanel</span> (cont. 1).

## <a name="WebviewPanel"></a><span class="code-item" id=2447>WebviewPanel</span> (cont. 1)

<a name="WebviewPanel.iconPath"></a><span class="ts" id=2450 data-target="#details-2450" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">iconPath</span><span>?</span><span>: </span><a class="type-ref" href="#IconPath">IconPath</a></span>
<div class="details collapse" id="details-2450">
<div class="comment"><p>Icon for the panel shown in UI.</p>
</div>
</div>

<a name="WebviewPanel.options"></a><span class="ts" id=2452 data-target="#details-2452" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">options</span><span>: </span><a class="type-ref" href="#WebviewPanelOptions">WebviewPanelOptions</a></span>
<div class="details collapse" id="details-2452">
<div class="comment"><p>Content settings for the webview panel.</p>
</div>
</div>

<a name="WebviewPanel.title"></a><span class="ts" id=2449 data-target="#details-2449" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2449">
<div class="comment"><p>Title of the panel shown in UI.</p>
</div>
</div>

<a name="WebviewPanel.viewColumn"></a><span class="ts" id=2453 data-target="#details-2453" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">viewColumn</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a></span>
<div class="details collapse" id="details-2453">
<div class="comment"><p>Editor position of the panel. This property is only set if the webview is in
one of the editor view columns.</p>
</div>
</div>

## <a name="WebviewPanel"></a><span class="code-item" id=2447>WebviewPanel</span> (cont. 2)

<a name="WebviewPanel.viewType"></a><span class="ts" id=2448 data-target="#details-2448" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">viewType</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2448">
<div class="comment"><p>Identifies the type of the webview panel, such as <code>&#39;markdown.preview&#39;</code>.</p>
</div>
</div>

<a name="WebviewPanel.visible"></a><span class="ts" id=2455 data-target="#details-2455" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">visible</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2455">
<div class="comment"><p>Whether the panel is visible.</p>
</div>
</div>

<a name="WebviewPanel.webview"></a><span class="ts" id=2451 data-target="#details-2451" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">webview</span><span>: </span><a class="type-ref" href="#Webview">Webview</a></span>
<div class="details collapse" id="details-2451">
<div class="comment"><p><a href="#Webview">Webview</a> belonging to the panel.</p>
</div>
</div>

#### Methods

## <a name="WebviewPanel"></a><span class="code-item" id=2447>WebviewPanel</span> (cont. 3)

<a name="WebviewPanel.dispose"></a><span class="ts" id=2463 data-target="#details-2463" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">dispose</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">any</span></span>
<div class="details collapse" id="details-2463">
<div class="comment"><p>Dispose of the webview panel.</p>
<p>This closes the panel if it showing and disposes of the resources owned by the webview.
Webview panels are also disposed when the user closes the webview panel. Both cases
fire the <a href="#WebviewPanel.onDidDispose">onDidDispose</a> event.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">any</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
