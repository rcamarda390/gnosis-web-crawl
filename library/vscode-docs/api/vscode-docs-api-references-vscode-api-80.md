---
title: "VS Code API: window (cont. 25)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: window (cont. 25)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-79.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-81.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: window (cont. 25).

## window (cont. 25)

<a name="window.registerFileDecorationProvider"></a><span class="ts" id=2867 data-target="#details-2867" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerFileDecorationProvider</span><span>(</span><span class="ident">provider</span><span>: </span><a class="type-ref" href="#FileDecorationProvider">FileDecorationProvider</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-2867">
<div class="comment"><p>Register a file decoration provider.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#FileDecorationProvider">FileDecorationProvider</a></td><td><div class="comment"><p>A <a href="#FileDecorationProvider">FileDecorationProvider</a>.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unregisters the provider.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 26)

<a name="window.registerTerminalLinkProvider"></a><span class="ts" id=2860 data-target="#details-2860" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerTerminalLinkProvider</span><span>(</span><span class="ident">provider</span><span>: </span><a class="type-ref" href="#TerminalLinkProvider&amp;lt;T&amp;gt;">TerminalLinkProvider</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-2860">
<div class="comment"><p>Register provider that enables the detection and handling of links within the terminal.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#TerminalLinkProvider&amp;lt;T&amp;gt;">TerminalLinkProvider</a></td><td><div class="comment"><p>The provider that provides the terminal links.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>Disposable that unregisters the provider.</p>
</div></td></tr>
</table>
</div>
</div>

## window (cont. 27)

<a name="window.registerTerminalProfileProvider"></a><span class="ts" id=2863 data-target="#details-2863" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">registerTerminalProfileProvider</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">provider</span><span>: </span><a class="type-ref" href="#TerminalProfileProvider">TerminalProfileProvider</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-2863">
<div class="comment"><p>Registers a provider for a contributed terminal profile.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The ID of the contributed terminal profile.</p>
</div></td></tr>
<tr><td><span class="ident">provider</span><span>: </span><a class="type-ref" href="#TerminalProfileProvider">TerminalProfileProvider</a></td><td><div class="comment"><p>The terminal profile provider.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">disposable</a> that unregisters the provider.</p>
</div></td></tr>
</table>
</div>
</div>
