---
title: "VS Code API: <a name=\"ExtensionTerminalOptions\"></a><span class=\"code-item\" id=3057>ExtensionTerminalOptions</span> (con"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ExtensionTerminalOptions\"></a><span class=\"code-item\" id=3057>ExtensionTerminalOptions</span> (con."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-297.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-299.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ExtensionTerminalOptions"></a><span class="code-item" id=3057>ExtensionTerminalOptions</span> (con.

## <a name="ExtensionTerminalOptions"></a><span class="code-item" id=3057>ExtensionTerminalOptions</span> (cont. 2)

<a name="ExtensionTerminalOptions.shellIntegrationNonce"></a><span class="ts" id=3064 data-target="#details-3064" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">shellIntegrationNonce</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3064">
<div class="comment"><p>The nonce to use to verify shell integration sequences are coming from a trusted source.
An example impact of UX of this is if the command line is reported with a nonce, it will
not need to verify with the user that the command line is correct before rerunning it
via the <a href="https://code.visualstudio.com/docs/terminal/shell-integration#_command-decorations-and-the-overview-ruler">shell integration command decoration</a>.</p>
<p>This should be used if the terminal includes <a href="https://code.visualstudio.com/docs/terminal/shell-integration#_supported-escape-sequences">custom shell integration support</a>.
It should be set to a random GUID. Inside the <a href="#Pseudoterminal">Pseudoterminal</a> implementation, this value
can be passed through in the relevant sequences to make them trusted.</p>
</div>
</div>

## <a name="FileChangeEvent"></a><span class="code-item" id=2331>FileChangeEvent</span>

<div class="comment"><p>The event filesystem providers must use to signal a file change.</p>
</div>

#### Properties

<a name="FileChangeEvent.type"></a><span class="ts" id=2332 data-target="#details-2332" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">type</span><span>: </span><a class="type-ref" href="#FileChangeType">FileChangeType</a></span>
<div class="details collapse" id="details-2332">
<div class="comment"><p>The type of change.</p>
</div>
</div>

<a name="FileChangeEvent.uri"></a><span class="ts" id=2333 data-target="#details-2333" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-2333">
<div class="comment"><p>The uri of the file that has changed.</p>
</div>
</div>

## <a name="FileChangeType"></a><span class="code-item" id=2327>FileChangeType</span>

<div class="comment"><p>Enumeration of file change types.</p>
</div>

#### Enumeration Members

<a name="FileChangeType.Changed"></a><span class="ts" id=2328 data-target="#details-2328" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Changed</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-2328">
<div class="comment"><p>The contents or metadata of a file have changed.</p>
</div>
</div>

<a name="FileChangeType.Created"></a><span class="ts" id=2329 data-target="#details-2329" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Created</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-2329">
<div class="comment"><p>A file has been created.</p>
</div>
</div>

<a name="FileChangeType.Deleted"></a><span class="ts" id=2330 data-target="#details-2330" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Deleted</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-2330">
<div class="comment"><p>A file has been deleted.</p>
</div>
</div>
