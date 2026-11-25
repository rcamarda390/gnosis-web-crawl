---
title: "VS Code API: debug (cont. 14)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: debug (cont. 14)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-16.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-18.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: debug (cont. 14).

## debug (cont. 14)

<a name="debug.stopDebugging"></a><span class="ts" id=4275 data-target="#details-4275" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">stopDebugging</span><span>(</span><span class="ident">session</span><span>?</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-4275">
<div class="comment"><p>Stop the given debug session or stop all debug sessions if session is omitted.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">session</span><span>?</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a></td><td><div class="comment"><p>The <a href="#DebugSession">debug session</a> to stop; if omitted all sessions are stopped.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">void</span>&gt;</td><td><div class="comment"><p>A thenable that resolves when the session(s) have been stopped.</p>
</div></td></tr>
</table>
</div>
</div>

## env

<div class="comment"><p>Namespace describing the environment the editor runs in.</p>
</div>

#### Variables

<a name="env.appHost"></a><span class="ts" id=2595 data-target="#details-2595" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appHost</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2595">
<div class="comment"><p>The hosted location of the application
On desktop this is &#39;desktop&#39;
In the web this is the specified embedder i.e. &#39;github.dev&#39;, &#39;codespaces&#39;, or &#39;web&#39; if the embedder
does not provide that information</p>
</div>
</div>

<a name="env.appName"></a><span class="ts" id=2593 data-target="#details-2593" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appName</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2593">
<div class="comment"><p>The application name of the editor, like &#39;VS Code&#39;.</p>
</div>
</div>

<a name="env.appRoot"></a><span class="ts" id=2594 data-target="#details-2594" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">appRoot</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2594">
<div class="comment"><p>The application root folder from which the editor is running.</p>
<p><em>Note</em> that the value is the empty string when running in an
environment that has no representation of an application root folder.</p>
</div>
</div>
