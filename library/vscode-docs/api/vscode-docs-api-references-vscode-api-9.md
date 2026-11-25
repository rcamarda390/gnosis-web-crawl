---
title: "VS Code API: commands (cont. 6)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: commands (cont. 6)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-8.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-10.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: commands (cont. 6).

## commands (cont. 6)

<a name="commands.registerTextEditorCommand"></a><span class="ts" id=2621 data-target="#details-2621" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerTextEditorCommand</span><span>(</span><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">callback</span><span>: </span>(textEditor: <a class="type-ref" href="#TextEditor">TextEditor</a>, edit: <a class="type-ref" href="#TextEditorEdit">TextEditorEdit</a>, args: <span class="type-intrinsic">any</span>[]) =&gt; <span class="type-intrinsic">void</span>, <span class="ident">thisArg</span><span>?</span><span>: </span><span class="type-intrinsic">any</span><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-2621">
<div class="comment"><p>Registers a text editor command that can be invoked via a keyboard shortcut,
a menu item, an action, or directly.</p>
<p>Text editor commands are different from ordinary <a href="#commands.registerCommand">commands</a> as
they only execute when there is an active editor when the command is called. Also, the
command handler of an editor command has access to the active editor and to an
<a href="#TextEditorEdit">edit</a>-builder. Note that the edit-builder is only valid while the
callback executes.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A unique identifier for the command.</p>
</div></td></tr>

## commands (cont. 7)

<tr><td><span class="ident">callback</span><span>: </span>(textEditor: <a class="type-ref" href="#TextEditor">TextEditor</a>, edit: <a class="type-ref" href="#TextEditorEdit">TextEditorEdit</a>, args: <span class="type-intrinsic">any</span>[]) =&gt; <span class="type-intrinsic">void</span></td><td><div class="comment"><p>A command handler function with access to an <a href="#TextEditor">editor</a> and an <a href="#TextEditorEdit">edit</a>.</p>
</div></td></tr>
<tr><td><span class="ident">thisArg</span><span>?</span><span>: </span><span class="type-intrinsic">any</span></td><td><div class="comment"><p>The <code>this</code> context used when invoking the handler function.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>Disposable which unregisters this command on disposal.</p>
</div></td></tr>
</table>
</div>
</div>
