---
title: "VS Code API: languages (cont. 59)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: languages (cont. 59)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-56.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-58.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: languages (cont. 59).

## languages (cont. 59)

<a name="languages.setLanguageConfiguration"></a><span class="ts" id=3712 data-target="#details-3712" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">setLanguageConfiguration</span><span>(</span><span class="ident">language</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">configuration</span><span>: </span><a class="type-ref" href="#LanguageConfiguration">LanguageConfiguration</a><span>)</span><span>: </span><a class="type-ref" href="#Disposable">Disposable</a></span>
<div class="details collapse" id="details-3712">
<div class="comment"><p>Set a <a href="#LanguageConfiguration">language configuration</a> for a language.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">language</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>A language identifier like <code>typescript</code>.</p>
</div></td></tr>
<tr><td><span class="ident">configuration</span><span>: </span><a class="type-ref" href="#LanguageConfiguration">LanguageConfiguration</a></td><td><div class="comment"><p>Language configuration.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#Disposable">Disposable</a></td><td><div class="comment"><p>A <a href="#Disposable">Disposable</a> that unsets this configuration.</p>
</div></td></tr>
</table>
</div>
</div>

## languages (cont. 60)

<a name="languages.setTextDocumentLanguage"></a><span class="ts" id=3552 data-target="#details-3552" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">setTextDocumentLanguage</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">languageId</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#TextDocument">TextDocument</a>&gt;</span>
<div class="details collapse" id="details-3552">
<div class="comment"><p>Set (and change) the <a href="#TextDocument.languageId">language</a> that is associated
with the given document.</p>
<p><em>Note</em> that calling this function will trigger the <a href="#workspace.onDidCloseTextDocument">onDidCloseTextDocument</a> event
followed by the <a href="#workspace.onDidOpenTextDocument">onDidOpenTextDocument</a> event.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document which language is to be changed</p>
</div></td></tr>
<tr><td><span class="ident">languageId</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The new language identifier.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#TextDocument">TextDocument</a>&gt;</td><td><div class="comment"><p>A thenable that resolves with the updated document.</p>
</div></td></tr>
</table>
</div>
</div>
