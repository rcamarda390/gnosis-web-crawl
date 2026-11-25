---
title: "VS Code API: <a name=\"ShellQuotingOptions\"></a><span class=\"code-item\" id=2175>ShellQuotingOptions</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ShellQuotingOptions\"></a><span class=\"code-item\" id=2175>ShellQuotingOptions</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-517.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-519.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ShellQuotingOptions"></a><span class="code-item" id=2175>ShellQuotingOptions</span>.

## <a name="ShellQuotingOptions"></a><span class="code-item" id=2175>ShellQuotingOptions</span>

<div class="comment"><p>The shell quoting options.</p>
</div>

#### Properties

<a name="ShellQuotingOptions.escape"></a><span class="ts" id=2176 data-target="#details-2176" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">escape</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; {charsToEscape: <span class="type-intrinsic">string</span>, escapeChar: <span class="type-intrinsic">string</span>}</span>
<div class="details collapse" id="details-2176">
<div class="comment"><p>The character used to do character escaping. If a string is provided only spaces
are escaped. If a <code>{ escapeChar, charsToEscape }</code> literal is provide all characters
in <code>charsToEscape</code> are escaped using the <code>escapeChar</code>.</p>
</div>
</div>

<a name="ShellQuotingOptions.strong"></a><span class="ts" id=2180 data-target="#details-2180" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">strong</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2180">
<div class="comment"><p>The character used for strong quoting. The string&#39;s length must be 1.</p>
</div>
</div>

<a name="ShellQuotingOptions.weak"></a><span class="ts" id=2181 data-target="#details-2181" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">weak</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2181">
<div class="comment"><p>The character used for weak quoting. The string&#39;s length must be 1.</p>
</div>
</div>

## <a name="SignatureHelp"></a><span class="code-item" id=1202>SignatureHelp</span>

<div class="comment"><p>Signature help represents the signature of something
callable. There can be multiple signatures but only one
active and only one active parameter.</p>
</div>

#### Constructors

<a name="SignatureHelp.SignatureHelp"></a><span class="ts" id=1204 data-target="#details-1204" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SignatureHelp</span><span>(</span><span>)</span><span>: </span><a class="type-ref" href="#SignatureHelp">SignatureHelp</a></span>
<div class="details collapse" id="details-1204">
<div class="comment"></div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#SignatureHelp">SignatureHelp</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="SignatureHelp.activeParameter"></a><span class="ts" id=1207 data-target="#details-1207" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">activeParameter</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-1207">
<div class="comment"><p>The active parameter of the active signature.</p>
</div>
</div>

<a name="SignatureHelp.activeSignature"></a><span class="ts" id=1206 data-target="#details-1206" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">activeSignature</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-1206">
<div class="comment"><p>The active signature.</p>
</div>
</div>

## <a name="SignatureHelp"></a><span class="code-item" id=1202>SignatureHelp</span> (cont. 1)

<a name="SignatureHelp.signatures"></a><span class="ts" id=1205 data-target="#details-1205" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">signatures</span><span>: </span><a class="type-ref" href="#SignatureInformation">SignatureInformation</a>[]</span>
<div class="details collapse" id="details-1205">
<div class="comment"><p>One or more signatures.</p>
</div>
</div>
