---
title: "VS Code API: languages (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: languages (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-31.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-33.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: languages (cont. 5).

## languages (cont. 5)

<a name="languages.getLanguages"></a><span class="ts" id=3550 data-target="#details-3550" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getLanguages</span><span>(</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>[]&gt;</span>
<div class="details collapse" id="details-3550">
<div class="comment"><p>Return the identifiers of all known languages.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">string</span>[]&gt;</td><td><div class="comment"><p>Promise resolving to an array of identifier strings.</p>
</div></td></tr>
</table>
</div>
</div>

## languages (cont. 6)

<a name="languages.match"></a><span class="ts" id=3556 data-target="#details-3556" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">match</span><span>(</span><span class="ident">selector</span><span>: </span><a class="type-ref" href="#DocumentSelector">DocumentSelector</a>, <span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a><span>)</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3556">
<div class="comment"><p>Compute the match between a document <a href="#DocumentSelector">selector</a> and a document. Values
greater than zero mean the selector matches the document.</p>
<p>A match is computed according to these rules:</p>
<ol>
<li>When <a href="#DocumentSelector">DocumentSelector</a> is an array, compute the match for each contained <code>DocumentFilter</code> or language identifier and take the maximum value.</li>
<li>A string will be desugared to become the <code>language</code>-part of a <a href="#DocumentFilter">DocumentFilter</a>, so <code>&quot;fooLang&quot;</code> is like <code>{ language: &quot;fooLang&quot; }</code>.</li>
<li>A <a href="#DocumentFilter">DocumentFilter</a> will be matched against the document by comparing its parts with the document. The following rules apply:<ol>
<li>When the <code>DocumentFilter</code> is empty (<code>{}</code>) the result is <code>0</code></li>
<li>When <code>scheme</code>, <code>language</code>, <code>pattern</code>, or <code>notebook</code> are defined but one doesn&#39;t match, the result is <code>0</code></li>
<li>Matching against <code>*</code> gives a score of <code>5</code>, matching via equality or via a glob-pattern gives a score of <code>10</code></li>
<li>The result is the maximum value of each match</li>
</ol>
</li>
</ol>
<p>Samples:</p>
