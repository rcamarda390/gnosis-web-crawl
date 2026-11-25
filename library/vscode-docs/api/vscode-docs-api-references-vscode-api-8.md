---
title: "VS Code API: commands (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: commands (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-7.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-9.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: commands (cont. 4).

## commands (cont. 4)

<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-ref">T</span>&gt;</td><td><div class="comment"><p>A thenable that resolves to the returned value of the given command. Returns <code>undefined</code> when
the command handler function doesn&#39;t return anything.</p>
</div></td></tr>
</table>
</div>
</div>

<a name="commands.getCommands"></a><span class="ts" id=2636 data-target="#details-2636" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getCommands</span><span>(</span><span class="ident">filterInternal</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>[]&gt;</span>
<div class="details collapse" id="details-2636">
<div class="comment"><p>Retrieve the list of all available commands. Commands starting with an underscore are
treated as internal commands.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">filterInternal</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>Set <code>true</code> to not see internal commands (starting with an underscore)</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>[]&gt;</td><td><div class="comment"><p>Thenable that resolves to a list of command ids.</p>
</div></td></tr>
</table>
</div>
</div>

## commands (cont. 5)

<a name="commands.registerCommand"></a><span class="ts" id=2613 data-target="#details-2613" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerCommand</span><span>(</span><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">callback</span><span>: </span>(args: <span class="type-intrinsic">any</span>[]) =&gt; <span class="type-intrinsic">any</span>, <span class="ident">thisArg</span><span>?</span><span>: </span><span class="type-intrinsic">any</span><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-2613">
<div class="comment"><p>Registers a command that can be invoked via a keyboard shortcut,
a menu item, an action, or directly.</p>
<p>Registering a command with an existing command identifier twice
will cause an error.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A unique identifier for the command.</p>
</div></td></tr>
<tr><td><span class="ident">callback</span><span>: </span>(args: <span class="type-intrinsic">any</span>[]) =&gt; <span class="type-intrinsic">any</span></td><td><div class="comment"><p>A command handler function.</p>
</div></td></tr>
<tr><td><span class="ident">thisArg</span><span>?</span><span>: </span><span class="type-intrinsic">any</span></td><td><div class="comment"><p>The <code>this</code> context used when invoking the handler function.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>Disposable which unregisters this command on disposal.</p>
</div></td></tr>
</table>
</div>
</div>
