---
title: "VS Code API: env (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: env (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-18.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-20.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: env (cont. 3).

## env (cont. 3)

<a name="env.remoteName"></a><span class="ts" id=2606 data-target="#details-2606" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">remoteName</span><span>: </span><span class="type-intrinsic">string</span> &#124; <span class="type-intrinsic">undefined</span></span>
<div class="details collapse" id="details-2606">
<div class="comment"><p>The name of a remote. Defined by extensions, popular samples are <code>wsl</code> for the Windows
Subsystem for Linux or <code>ssh-remote</code> for remotes using a secure shell.</p>
<p><em>Note</em> that the value is <code>undefined</code> when there is no remote extension host but that the
value is defined in all extension hosts (local and remote) in case a remote extension host
exists. Use <a href="#Extension.extensionKind">Extension.extensionKind</a> to know if
a specific extension runs remote or not.</p>
</div>
</div>

<a name="env.sessionId"></a><span class="ts" id=2600 data-target="#details-2600" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">sessionId</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2600">
<div class="comment"><p>A unique identifier for the current session.
Changes each time the editor is started.</p>
</div>
</div>

<a name="env.shell"></a><span class="ts" id=2607 data-target="#details-2607" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">shell</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2607">
<div class="comment"><p>The detected default shell for the extension host, this is overridden by the
<code>terminal.integrated.defaultProfile</code> setting for the extension host&#39;s platform. Note that in
environments that do not support a shell the value is the empty string.</p>
</div>
</div>

## env (cont. 4)

<a name="env.uiKind"></a><span class="ts" id=2608 data-target="#details-2608" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uiKind</span><span>: </span><a class="type-ref" href="#UIKind">UIKind</a></span>
<div class="details collapse" id="details-2608">
<div class="comment"><p>The UI kind property indicates from which UI extensions
are accessed from. For example, extensions could be accessed
from a desktop application or a web browser.</p>
</div>
</div>

<a name="env.uriScheme"></a><span class="ts" id=2596 data-target="#details-2596" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uriScheme</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2596">
<div class="comment"><p>The custom uri scheme the editor registers to in the operating system.</p>
</div>
</div>

#### Events

<a name="env.onDidChangeLogLevel"></a><span class="ts" id=2610 data-target="#details-2610" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeLogLevel</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#LogLevel">LogLevel</a>&gt;</span>
<div class="details collapse" id="details-2610">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the log level of the editor changes.</p>
</div>
</div>

<a name="env.onDidChangeShell"></a><span class="ts" id=2605 data-target="#details-2605" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeShell</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">string</span>&gt;</span>
<div class="details collapse" id="details-2605">
<div class="comment"><p>An <a href="#Event">Event</a> which fires when the default shell changes. This fires with the new
shell path.</p>
</div>
</div>
