---
title: "VS Code API: env (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: env (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-19.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-21.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: env (cont. 5).

## env (cont. 5)

<a name="env.onDidChangeTelemetryEnabled"></a><span class="ts" id=2604 data-target="#details-2604" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeTelemetryEnabled</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">boolean</span>&gt;</span>
<div class="details collapse" id="details-2604">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the user enabled or disables telemetry.
<code>true</code> if the user has enabled telemetry or <code>false</code> if the user has disabled telemetry.</p>
</div>
</div>

#### Functions

## env (cont. 6)

<a name="env.asExternalUri"></a><span class="ts" id=2591 data-target="#details-2591" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">asExternalUri</span><span>(</span><span class="ident">target</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#Uri">Uri</a>&gt;</span>
<div class="details collapse" id="details-2591">
<div class="comment"><p>Resolves a uri to a form that is accessible externally.</p>
<h4 id="http-or-https-scheme"><code>http:</code> or <code>https:</code> scheme</h4>
<p>Resolves an <em>external</em> uri, such as a <code>http:</code> or <code>https:</code> link, from where the extension is running to a
uri to the same resource on the client machine.</p>
<p>This is a no-op if the extension is running on the client machine.</p>
<p>If the extension is running remotely, this function automatically establishes a port forwarding tunnel
from the local machine to <code>target</code> on the remote and returns a local uri to the tunnel. The lifetime of
the port forwarding tunnel is managed by the editor and the tunnel can be closed by the user.</p>
<p><em>Note</em> that uris passed through <code>openExternal</code> are automatically resolved and you should not call <code>asExternalUri</code> on them.</p>
<h4 id="vscodeenvurischeme"><code>vscode.env.uriScheme</code></h4>
<p>Creates a uri that - if opened in a browser (e.g. via <code>openExternal</code>) - will result in a registered <a href="#UriHandler">UriHandler</a>
to trigger.</p>
<p>Extensions should not make any assumptions about the resulting uri and should not alter it in any way.
Rather, extensions can e.g. use this uri in an authentication flow, by adding the uri as callback query
argument to the server to authenticate to.</p>
<p><em>Note</em> that if the server decides to add additional query parameters to the uri (e.g. a token or secret), it
