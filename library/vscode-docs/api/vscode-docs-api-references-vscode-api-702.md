---
title: "VS Code API: <a name=\"WebviewPanelOptions\"></a><span class=\"code-item\" id=2444>WebviewPanelOptions</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WebviewPanelOptions\"></a><span class=\"code-item\" id=2444>WebviewPanelOptions</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-701.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-703.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WebviewPanelOptions"></a><span class="code-item" id=2444>WebviewPanelOptions</span>.

## <a name="WebviewPanelOptions"></a><span class="code-item" id=2444>WebviewPanelOptions</span>

<div class="comment"><p>Content settings for a webview panel.</p>
</div>

#### Properties

<a name="WebviewPanelOptions.enableFindWidget"></a><span class="ts" id=2445 data-target="#details-2445" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">enableFindWidget</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2445">
<div class="comment"><p>Controls if the find widget is enabled in the panel.</p>
<p>Defaults to <code>false</code>.</p>
</div>
</div>

<a name="WebviewPanelOptions.retainContextWhenHidden"></a><span class="ts" id=2446 data-target="#details-2446" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">retainContextWhenHidden</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2446">
<div class="comment"><p>Controls if the webview panel&#39;s content (iframe) is kept around even when the panel
is no longer visible.</p>
<p>Normally the webview panel&#39;s html context is created when the panel becomes visible
and destroyed when it is hidden. Extensions that have complex state
or UI can set the <code>retainContextWhenHidden</code> to make the editor keep the webview
context around, even when the webview moves to a background tab. When a webview using
<code>retainContextWhenHidden</code> becomes hidden, its scripts and other dynamic content are suspended.
When the panel becomes visible again, the context is automatically restored
in the exact same state it was in originally. You cannot send messages to a
hidden webview, even with <code>retainContextWhenHidden</code> enabled.</p>
<p><code>retainContextWhenHidden</code> has a high memory overhead and should only be used if
your panel&#39;s context cannot be quickly saved and restored.</p>
</div>
</div>

## <a name="WebviewPanelSerializer"></a><span class="code-item" id=2466>WebviewPanelSerializer&lt;T&gt;</span>

<div class="comment"><p>Restore webview panels that have been persisted when vscode shuts down.</p>
<p>There are two types of webview persistence:</p>
<ul>
<li>Persistence within a session.</li>
<li>Persistence across sessions (across restarts of the editor).</li>
</ul>
<p>A <code>WebviewPanelSerializer</code> is only required for the second case: persisting a webview across sessions.</p>
<p>Persistence within a session allows a webview to save its state when it becomes hidden
and restore its content from this state when it becomes visible again. It is powered entirely
by the webview content itself. To save off a persisted state, call <code>acquireVsCodeApi().setState()</code> with
any json serializable object. To restore the state again, call <code>getState()</code></p>
<pre class="shiki" data-lang="js" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// Within the webview</span></span>
<span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">acquireVsCodeApi</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">();</span></span>
<span class="line"></span>
<span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// Get existing state</span></span>
