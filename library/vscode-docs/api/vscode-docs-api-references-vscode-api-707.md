---
title: "VS Code API: <a name=\"WebviewViewResolveContext\"></a><span class=\"code-item\" id=2484>WebviewViewResolveContext&lt;T&gt;<"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WebviewViewResolveContext\"></a><span class=\"code-item\" id=2484>WebviewViewResolveContext&lt;T&gt;<."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-706.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-708.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WebviewViewResolveContext"></a><span class="code-item" id=2484>WebviewViewResolveContext&lt;T&gt;<.

## <a name="WebviewViewResolveContext"></a><span class="code-item" id=2484>WebviewViewResolveContext&lt;T&gt;</span>

<div class="comment"><p>Additional information the webview view being resolved.</p>
</div>

#### Properties

<a name="WebviewViewResolveContext.state"></a><span class="ts" id=2486 data-target="#details-2486" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">state</span><span>: </span><span class="type-ref">T</span></span>
<div class="details collapse" id="details-2486">
<div class="comment"><p>Persisted state from the webview content.</p>
<p>To save resources, the editor normally deallocates webview documents (the iframe content) that are not visible.
For example, when the user collapse a view or switches to another top level activity in the sidebar, the
<a href="#WebviewView">WebviewView</a> itself is kept alive but the webview&#39;s underlying document is deallocated. It is recreated when
the view becomes visible again.</p>
<p>You can prevent this behavior by setting [WebviewOptions.retainContextWhenHidden retainContextWhenHidden](#WebviewOptions.retainContextWhenHidden retainContextWhenHidden) in the <a href="#WebviewOptions">WebviewOptions</a>.
However this increases resource usage and should be avoided wherever possible. Instead, you can use
persisted state to save off a webview&#39;s state so that it can be quickly recreated as needed.</p>
<p>To save off a persisted state, inside the webview call <code>acquireVsCodeApi().setState()</code> with
any json serializable object. To restore the state again, call <code>getState()</code>. For example:</p>
<pre class="shiki" data-lang="js" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// Within the webview</span></span>

## <a name="WebviewViewResolveContext"></a><span class="code-item" id=2484>WebviewViewResolveContext&lt;T&gt;</span> (cont. 1)

<span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">acquireVsCodeApi</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">();</span></span>
<span class="line"></span>
<span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// Get existing state</span></span>
<span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> oldState</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">getState</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">() || { </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">value:</span><span style="--shiki-dark:#B5CEA8;--shiki-light:#098658"> 0</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> };</span></span>
<span class="line"></span>
<span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// Update state</span></span>
