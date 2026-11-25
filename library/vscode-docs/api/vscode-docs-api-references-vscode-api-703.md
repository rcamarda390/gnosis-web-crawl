---
title: "VS Code API: <a name=\"WebviewPanelSerializer\"></a><span class=\"code-item\" id=2466>WebviewPanelSerializer&lt;T&gt;</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WebviewPanelSerializer\"></a><span class=\"code-item\" id=2466>WebviewPanelSerializer&lt;T&gt;</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-702.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-704.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WebviewPanelSerializer"></a><span class="code-item" id=2466>WebviewPanelSerializer&lt;T&gt;</span>.

## <a name="WebviewPanelSerializer"></a><span class="code-item" id=2466>WebviewPanelSerializer&lt;T&gt;</span> (cont. 1)

<span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> oldState</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">getState</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">() || { </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">value:</span><span style="--shiki-dark:#B5CEA8;--shiki-light:#098658"> 0</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> };</span></span>
<span class="line"></span>
<span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// Update state</span></span>
<span class="line"><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">setState</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">({ </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">value:</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080"> oldState</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">value</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> + </span><span style="--shiki-dark:#B5CEA8;--shiki-light:#098658">1</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> });</span></span>
<span class="line"></span></code></pre>
<p>A <code>WebviewPanelSerializer</code> extends this persistence across restarts of the editor. When the editor is shutdown,
it will save off the state from <code>setState</code> of all webviews that have a serializer. When the
webview first becomes visible after the restart, this state is passed to <code>deserializeWebviewPanel</code>.
The extension can then restore the old <code>WebviewPanel</code> from this state.</p>
</div>

#### Methods

## <a name="WebviewPanelSerializer"></a><span class="code-item" id=2466>WebviewPanelSerializer&lt;T&gt;</span> (cont. 2)

<a name="WebviewPanelSerializer.deserializeWebviewPanel"></a><span class="ts" id=2469 data-target="#details-2469" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">deserializeWebviewPanel</span><span>(</span><span class="ident">webviewPanel</span><span>: </span><a class="type-ref" href="#WebviewPanel">WebviewPanel</a>, <span class="ident">state</span><span>: </span><span class="type-ref">T</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2469">
<div class="comment"><p>Restore a webview panel from its serialized <code>state</code>.</p>
<p>Called when a serialized webview first becomes visible.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">webviewPanel</span><span>: </span><a class="type-ref" href="#WebviewPanel">WebviewPanel</a></td><td><div class="comment"><p>Webview panel to restore. The serializer should take ownership of this panel. The
serializer must restore the webview&#39;s <code>.html</code> and hook up all webview events.</p>
</div></td></tr>
<tr><td><span class="ident">state</span><span>: </span><span class="type-ref">T</span></td><td><div class="comment"><p>Persisted state from the webview content.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>Thenable indicating that the webview has been fully restored.</p>
</div></td></tr>
</table>
</div>
</div>
