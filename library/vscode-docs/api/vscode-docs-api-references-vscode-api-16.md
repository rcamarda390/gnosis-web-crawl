---
title: "VS Code API: debug (cont. 12)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: debug (cont. 12)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-15.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-17.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: debug (cont. 12).

## debug (cont. 12)

<a name="debug.startDebugging"></a><span class="ts" id=4270 data-target="#details-4270" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">startDebugging</span><span>(</span><span class="ident">folder</span><span>: </span><a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a>, <span class="ident">nameOrConfiguration</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#DebugConfiguration">DebugConfiguration</a>, <span class="ident">parentSessionOrOptions</span><span>?</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a> &#124; <a class="type-ref" href="#DebugSessionOptions">DebugSessionOptions</a><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</span>
<div class="details collapse" id="details-4270">
<div class="comment"><p>Start debugging by using either a named launch or named compound configuration,
or by directly passing a <a href="#DebugConfiguration">DebugConfiguration</a>.
The named configurations are looked up in &#39;.vscode/launch.json&#39; found in the given folder.
Before debugging starts, all unsaved files are saved and the launch configurations are brought up-to-date.
Folder specific variables used in the configuration (e.g. &#39;${workspaceFolder}&#39;) are resolved against the given folder.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">folder</span><span>: </span><a class="type-ref" href="#WorkspaceFolder">WorkspaceFolder</a></td><td><div class="comment"><p>The <a href="#WorkspaceFolder">workspace folder</a> for looking up named configurations and resolving variables or <code>undefined</code> for a non-folder setup.</p>
</div></td></tr>

## debug (cont. 13)

<tr><td><span class="ident">nameOrConfiguration</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#DebugConfiguration">DebugConfiguration</a></td><td><div class="comment"><p>Either the name of a debug or compound configuration or a <a href="#DebugConfiguration">DebugConfiguration</a> object.</p>
</div></td></tr>
<tr><td><span class="ident">parentSessionOrOptions</span><span>?</span><span>: </span><a class="type-ref" href="#DebugSession">DebugSession</a> &#124; <a class="type-ref" href="#DebugSessionOptions">DebugSessionOptions</a></td><td><div class="comment"><p>Debug session options. When passed a parent <a href="#DebugSession">debug session</a>, assumes options with just this parent session.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</td><td><div class="comment"><p>A thenable that resolves when debugging could be successfully started.</p>
</div></td></tr>
</table>
</div>
</div>
