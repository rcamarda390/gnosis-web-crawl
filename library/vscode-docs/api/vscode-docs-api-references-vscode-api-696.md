---
title: "VS Code API: <a name=\"Webview\"></a><span class=\"code-item\" id=2433>Webview</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Webview\"></a><span class=\"code-item\" id=2433>Webview</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-695.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-697.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Webview"></a><span class="code-item" id=2433>Webview</span> (cont. 3).

## <a name="Webview"></a><span class="code-item" id=2433>Webview</span> (cont. 3)

<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">    vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000FF">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">postMessage</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000FF">({ </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">message:</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515"> 'hello!'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000FF"> });</span></span>
<span class="line"><span style="--shiki-dark:#808080;--shiki-light:#800000">&#x3C;/</span><span style="--shiki-dark:#569CD6;--shiki-light:#800000">script</span><span style="--shiki-dark:#808080;--shiki-light:#800000">></span></span></code></pre>
<p>To load a resources from the workspace inside a webview, use the <a href="#Webview.asWebviewUri">asWebviewUri</a> method
and ensure the resource&#39;s directory is listed in <a href="#WebviewOptions.localResourceRoots">WebviewOptions.localResourceRoots</a>.</p>
<p>Keep in mind that even though webviews are sandboxed, they still allow running scripts and loading arbitrary content,
so extensions must follow all standard web security best practices when working with webviews. This includes
properly sanitizing all untrusted input (including content from the workspace) and
setting a <a href="https://aka.ms/vscode-api-webview-csp">content security policy</a>.</p>
</div>
</div>

<a name="Webview.options"></a><span class="ts" id=2434 data-target="#details-2434" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">options</span><span>: </span><a class="type-ref" href="#WebviewOptions">WebviewOptions</a></span>
<div class="details collapse" id="details-2434">
<div class="comment"><p>Content settings for the webview.</p>
</div>
</div>

#### Methods

## <a name="Webview"></a><span class="code-item" id=2433>Webview</span> (cont. 4)

<a name="Webview.asWebviewUri"></a><span class="ts" id=2441 data-target="#details-2441" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">asWebviewUri</span><span>(</span><span class="ident">localResource</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-2441">
<div class="comment"><p>Convert a uri for the local file system to one that can be used inside webviews.</p>
<p>Webviews cannot directly load resources from the workspace or local file system using <code>file:</code> uris. The
<code>asWebviewUri</code> function takes a local <code>file:</code> uri and converts it into a uri that can be used inside of
a webview to load the same resource:</p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">webview</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">html</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">`&#x3C;img src="</span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">${</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">webview</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000FF">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">asWebviewUri</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000FF">(</span></span>
