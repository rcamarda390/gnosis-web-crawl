---
title: "VS Code API: <a name=\"CodeLens\"></a><span class=\"code-item\" id=654>CodeLens</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CodeLens\"></a><span class=\"code-item\" id=654>CodeLens</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-172.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-174.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CodeLens"></a><span class="code-item" id=654>CodeLens</span>.

## <a name="CodeLens"></a><span class="code-item" id=654>CodeLens</span>

<div class="comment"><p>A code lens represents a <a href="#Command">Command</a> that should be shown along with
source text, like the number of references, a way to run tests, etc.</p>
<p>A code lens is <em>unresolved</em> when no command is associated to it. For performance
reasons the creation of a code lens and resolving should be done to two stages.</p>
<p><em>See also</em></p>
<ul>
<li><a href="#CodeLensProvider.provideCodeLenses">CodeLensProvider.provideCodeLenses</a></li>
<li><a href="#CodeLensProvider.resolveCodeLens">CodeLensProvider.resolveCodeLens</a></li>
</ul>
</div>

#### Constructors

<a name="CodeLens.CodeLens"></a><span class="ts" id=656 data-target="#details-656" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">CodeLens</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">command</span><span>?</span><span>: </span><a class="type-ref" href="#Command">Command</a><span>)</span><span>: </span><a class="type-ref" href="#CodeLens">CodeLens</a></span>
<div class="details collapse" id="details-656">
<div class="comment"><p>Creates a new code lens object.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The range to which this code lens applies.</p>
</div></td></tr>
<tr><td><span class="ident">command</span><span>?</span><span>: </span><a class="type-ref" href="#Command">Command</a></td><td><div class="comment"><p>The command associated to this code lens.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#CodeLens">CodeLens</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

## <a name="CodeLens"></a><span class="code-item" id=654>CodeLens</span> (cont. 1)

<a name="CodeLens.command"></a><span class="ts" id=660 data-target="#details-660" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>?</span><span>: </span><a class="type-ref" href="#Command">Command</a></span>
<div class="details collapse" id="details-660">
<div class="comment"><p>The command this code lens represents.</p>
</div>
</div>

<a name="CodeLens.isResolved"></a><span class="ts" id=661 data-target="#details-661" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isResolved</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-661">
<div class="comment"><p><code>true</code> when there is a command associated.</p>
</div>
</div>

<a name="CodeLens.range"></a><span class="ts" id=659 data-target="#details-659" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-659">
<div class="comment"><p>The range in which this code lens is valid. Should only span a single line.</p>
</div>
</div>

## <a name="CodeLensProvider"></a><span class="code-item" id=662>CodeLensProvider&lt;T&gt;</span>

<div class="comment"><p>A code lens provider adds <a href="#Command">commands</a> to source text. The commands will be shown
as dedicated horizontal lines in between the source text.</p>
</div>

#### Events

<a name="CodeLensProvider.onDidChangeCodeLenses"></a><span class="ts" id=664 data-target="#details-664" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeCodeLenses</span><span>?</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-664">
<div class="comment"><p>An optional event to signal that the code lenses from this provider have changed.</p>
</div>
</div>

#### Methods
