---
title: "VS Code API: <a name=\"Webview\"></a><span class=\"code-item\" id=2433>Webview</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Webview\"></a><span class=\"code-item\" id=2433>Webview</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-694.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-696.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Webview"></a><span class="code-item" id=2433>Webview</span> (cont. 1).

## <a name="Webview"></a><span class="code-item" id=2433>Webview</span> (cont. 1)

<a name="Webview.cspSource"></a><span class="ts" id=2443 data-target="#details-2443" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cspSource</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2443">
<div class="comment"><p>Content security policy source for webview resources.</p>
<p>This is the origin that should be used in a content security policy rule:</p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">img-src https: </span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">${</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">webview</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000FF">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">cspSource</span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">}</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515"> ...;</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">;</span></span>
<span class="line"></span></code></pre>
</div>
</div>

## <a name="Webview"></a><span class="code-item" id=2433>Webview</span> (cont. 2)

<a name="Webview.html"></a><span class="ts" id=2435 data-target="#details-2435" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">html</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2435">
<div class="comment"><p>HTML contents of the webview.</p>
<p>This should be a complete, valid html document. Changing this property causes the webview to be reloaded.</p>
<p>Webviews are sandboxed from normal extension process, so all communication with the webview must use
message passing. To send a message from the extension to the webview, use <a href="#Webview.postMessage">postMessage</a>.
To send message from the webview back to an extension, use the <code>acquireVsCodeApi</code> function inside the webview
to get a handle to the editor&#39;s api and then call <code>.postMessage()</code>:</p>
<pre class="shiki" data-lang="html" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#808080;--shiki-light:#800000">&#x3C;</span><span style="--shiki-dark:#569CD6;--shiki-light:#800000">script</span><span style="--shiki-dark:#808080;--shiki-light:#800000">></span></span>
<span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">    const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> =</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26"> acquireVsCodeApi</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000FF">(); </span><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// acquireVsCodeApi can only be invoked once</span></span>
