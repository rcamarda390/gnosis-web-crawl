---
title: "VS Code API: <a name=\"DocumentLink\"></a><span class=\"code-item\" id=1343>DocumentLink</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"DocumentLink\"></a><span class=\"code-item\" id=1343>DocumentLink</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-263.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-265.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="DocumentLink"></a><span class="code-item" id=1343>DocumentLink</span>.

## <a name="DocumentLink"></a><span class="code-item" id=1343>DocumentLink</span>

<div class="comment"><p>A document link is a range in a text document that links to an internal or external resource, like another
text document or a web site.</p>
</div>

#### Constructors

<a name="DocumentLink.DocumentLink"></a><span class="ts" id=1345 data-target="#details-1345" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">DocumentLink</span><span>(</span><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">target</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><a class="type-ref" href="#DocumentLink">DocumentLink</a></span>
<div class="details collapse" id="details-1345">
<div class="comment"><p>Creates a new document link.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The range the document link applies to. Must not be empty.</p>
</div></td></tr>
<tr><td><span class="ident">target</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>The uri the document link points to.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#DocumentLink">DocumentLink</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="DocumentLink.range"></a><span class="ts" id=1348 data-target="#details-1348" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-1348">
<div class="comment"><p>The range this link applies to.</p>
</div>
</div>

## <a name="DocumentLink"></a><span class="code-item" id=1343>DocumentLink</span> (cont. 1)

<a name="DocumentLink.target"></a><span class="ts" id=1349 data-target="#details-1349" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">target</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-1349">
<div class="comment"><p>The uri this link points to.</p>
</div>
</div>

<a name="DocumentLink.tooltip"></a><span class="ts" id=1350 data-target="#details-1350" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1350">
<div class="comment"><p>The tooltip text when you hover over this link.</p>
<p>If a tooltip is provided, is will be displayed in a string that includes instructions on how to
trigger the link, such as <code>{0} (ctrl + click)</code>. The specific instructions vary depending on OS,
user settings, and localization.</p>
</div>
</div>

## <a name="DocumentLinkProvider"></a><span class="code-item" id=1351>DocumentLinkProvider&lt;T&gt;</span>

<div class="comment"><p>The document link provider defines the contract between extensions and feature of showing
links in the editor.</p>
</div>

#### Methods
