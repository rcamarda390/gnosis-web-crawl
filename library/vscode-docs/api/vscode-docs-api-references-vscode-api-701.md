---
title: "VS Code API: <a name=\"WebviewPanel\"></a><span class=\"code-item\" id=2447>WebviewPanel</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WebviewPanel\"></a><span class=\"code-item\" id=2447>WebviewPanel</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-700.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-702.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WebviewPanel"></a><span class="code-item" id=2447>WebviewPanel</span> (cont. 4).

## <a name="WebviewPanel"></a><span class="code-item" id=2447>WebviewPanel</span> (cont. 4)

<a name="WebviewPanel.reveal"></a><span class="ts" id=2459 data-target="#details-2459" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">reveal</span><span>(</span><span class="ident">viewColumn</span><span>?</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a>, <span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-2459">
<div class="comment"><p>Show the webview panel in a given column.</p>
<p>A webview panel may only show in a single column at a time. If it is already showing, this
method moves it to a new column.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">viewColumn</span><span>?</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a></td><td><div class="comment"><p>View column to show the panel in. Shows in the current <a href="#WebviewPanel.viewColumn">WebviewPanel.viewColumn</a> if undefined.</p>
</div></td></tr>
<tr><td><span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>When <code>true</code>, the webview will not take focus.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="WebviewPanelOnDidChangeViewStateEvent"></a><span class="code-item" id=2464>WebviewPanelOnDidChangeViewStateEvent</span>

<div class="comment"><p>Event fired when a <a href="#WebviewPanel">webview panel&#39;s</a> view state changes.</p>
</div>

#### Properties

<a name="WebviewPanelOnDidChangeViewStateEvent.webviewPanel"></a><span class="ts" id=2465 data-target="#details-2465" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">webviewPanel</span><span>: </span><a class="type-ref" href="#WebviewPanel">WebviewPanel</a></span>
<div class="details collapse" id="details-2465">
<div class="comment"><p><a href="#WebviewPanel">WebviewPanel</a> whose view state changed.</p>
</div>
</div>
