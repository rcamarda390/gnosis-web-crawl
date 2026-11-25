---
title: "VS Code API: <a name=\"WebviewViewProvider\"></a><span class=\"code-item\" id=2487>WebviewViewProvider</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"WebviewViewProvider\"></a><span class=\"code-item\" id=2487>WebviewViewProvider</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-705.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-707.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="WebviewViewProvider"></a><span class="code-item" id=2487>WebviewViewProvider</span>.

## <a name="WebviewViewProvider"></a><span class="code-item" id=2487>WebviewViewProvider</span>

<div class="comment"><p>Provider for creating <a href="#WebviewView">WebviewView</a> elements.</p>
</div>

#### Methods

<a name="WebviewViewProvider.resolveWebviewView"></a><span class="ts" id=2489 data-target="#details-2489" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">resolveWebviewView</span><span>(</span><span class="ident">webviewView</span><span>: </span><a class="type-ref" href="#WebviewView">WebviewView</a>, <span class="ident">context</span><span>: </span><a class="type-ref" href="#WebviewViewResolveContext&amp;lt;T&amp;gt;">WebviewViewResolveContext</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-2489">
<div class="comment"><p>Resolves a webview view.</p>
<p><code>resolveWebviewView</code> is called when a view first becomes visible. This may happen when the view is
first loaded or when the user hides and then shows a view again.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">webviewView</span><span>: </span><a class="type-ref" href="#WebviewView">WebviewView</a></td><td><div class="comment"><p>Webview view to restore. The provider should take ownership of this view. The
   provider must set the webview&#39;s <code>.html</code> and hook up all webview events it is interested in.</p>
</div></td></tr>
<tr><td><span class="ident">context</span><span>: </span><a class="type-ref" href="#WebviewViewResolveContext&amp;lt;T&amp;gt;">WebviewViewResolveContext</a></td><td><div class="comment"><p>Additional metadata about the view being resolved.</p>
</div></td></tr>

## <a name="WebviewViewProvider"></a><span class="code-item" id=2487>WebviewViewProvider</span> (cont. 1)

<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>Cancellation token indicating that the view being provided is no longer needed.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span> &#124; <span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>Optional thenable indicating that the view has been fully resolved.</p>
</div></td></tr>
</table>
</div>
</div>
