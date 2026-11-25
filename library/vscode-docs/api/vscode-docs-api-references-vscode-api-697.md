---
title: "VS Code API: <a name=\"Webview\"></a><span class=\"code-item\" id=2433>Webview</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Webview\"></a><span class=\"code-item\" id=2433>Webview</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-696.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-698.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Webview"></a><span class="code-item" id=2433>Webview</span> (cont. 5).

## <a name="Webview"></a><span class="code-item" id=2433>Webview</span> (cont. 5)

<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">  vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000FF">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">Uri</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000FF">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">file</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000FF">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'/Users/codey/workspace/cat.gif'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000FF">)</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000FF">)</span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">}</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">">`</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">;</span></span>
<span class="line"></span></code></pre>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">localResource</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"></div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="Webview"></a><span class="code-item" id=2433>Webview</span> (cont. 6)

<a name="Webview.postMessage"></a><span class="ts" id=2438 data-target="#details-2438" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">postMessage</span><span>(</span><span class="ident">message</span><span>: </span><span class="type-intrinsic">any</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</span>
<div class="details collapse" id="details-2438">
<div class="comment"><p>Post a message to the webview content.</p>
<p>Messages are only delivered if the webview is live (either visible or in the
background with <code>retainContextWhenHidden</code>).</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">message</span><span>: </span><span class="type-intrinsic">any</span></td><td><div class="comment"><p>Body of the message. This must be a string or other json serializable object.</p>
<p>  For older versions of vscode, if an <code>ArrayBuffer</code> is included in <code>message</code>,
  it will not be serialized properly and will not be received by the webview.
  Similarly any TypedArrays, such as a <code>Uint8Array</code>, will be very inefficiently
  serialized and will also not be recreated as a typed array inside the webview.</p>
<p>  However if your extension targets vscode 1.57+ in the <code>engines</code> field of its
  <code>package.json</code>, any <code>ArrayBuffer</code> values that appear in <code>message</code> will be more
  efficiently transferred to the webview and will also be correctly recreated inside
  of the webview.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</td><td><div class="comment"><p>A promise that resolves when the message is posted to a webview or when it is
