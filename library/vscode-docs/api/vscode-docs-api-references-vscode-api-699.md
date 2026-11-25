---
title: "VS Code API: <a name=\"WebviewOptions\"></a><span class=\"code-item\" id=2427>WebviewOptions</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WebviewOptions\"></a><span class=\"code-item\" id=2427>WebviewOptions</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-698.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-700.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WebviewOptions"></a><span class="code-item" id=2427>WebviewOptions</span> (cont. 1).

## <a name="WebviewOptions"></a><span class="code-item" id=2427>WebviewOptions</span> (cont. 1)

<a name="WebviewOptions.localResourceRoots"></a><span class="ts" id=2431 data-target="#details-2431" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">localResourceRoots</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#Uri">Uri</a>[]</span>
<div class="details collapse" id="details-2431">
<div class="comment"><p>Root paths from which the webview can load local (filesystem) resources using uris from <code>asWebviewUri</code></p>
<p>Default to the root folders of the current workspace plus the extension&#39;s install directory.</p>
<p>Pass in an empty array to disallow access to any local resources.</p>
</div>
</div>

<a name="WebviewOptions.portMapping"></a><span class="ts" id=2432 data-target="#details-2432" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">portMapping</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#WebviewPortMapping">WebviewPortMapping</a>[]</span>
<div class="details collapse" id="details-2432">
<div class="comment"><p>Mappings of localhost ports used inside the webview.</p>
<p>Port mapping allow webviews to transparently define how localhost ports are resolved. This can be used
to allow using a static localhost port inside the webview that is resolved to random port that a service is
running on.</p>
<p>If a webview accesses localhost content, we recommend that you specify port mappings even if
the <code>webviewPort</code> and <code>extensionHostPort</code> ports are the same.</p>
<p><em>Note</em> that port mappings only work for <code>http</code> or <code>https</code> urls. Websocket urls (e.g. <code>ws://localhost:3000</code>)
cannot be mapped to another port.</p>
</div>
</div>

## <a name="WebviewPanel"></a><span class="code-item" id=2447>WebviewPanel</span>

<div class="comment"><p>A panel that contains a <a href="#Webview">Webview</a>.</p>
</div>

#### Events

<a name="WebviewPanel.onDidChangeViewState"></a><span class="ts" id=2456 data-target="#details-2456" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeViewState</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#WebviewPanelOnDidChangeViewStateEvent">WebviewPanelOnDidChangeViewStateEvent</a>&gt;</span>
<div class="details collapse" id="details-2456">
<div class="comment"><p>Fired when the panel&#39;s view state changes.</p>
</div>
</div>

<a name="WebviewPanel.onDidDispose"></a><span class="ts" id=2457 data-target="#details-2457" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidDispose</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2457">
<div class="comment"><p>Fired when the panel is disposed.</p>
<p>This may be because the user closed the panel or because <a href="#WebviewPanel.dispose">dispose</a> was
called on it.</p>
<p>Trying to use the panel after it has been disposed throws an exception.</p>
</div>
</div>

#### Properties

<a name="WebviewPanel.active"></a><span class="ts" id=2454 data-target="#details-2454" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">active</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2454">
<div class="comment"><p>Whether the panel is active (focused by the user).</p>
</div>
</div>
