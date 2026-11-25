---
title: "VS Code API: <a name=\"TextDocument\"></a><span class=\"code-item\" id=15>TextDocument</span> (cont. 4)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TextDocument\"></a><span class=\"code-item\" id=15>TextDocument</span> (cont. 4)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-626.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-628.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 4).

## <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 4)

<a name="TextDocument.getText"></a><span class="ts" id=40 data-target="#details-40" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getText</span><span>(</span><span class="ident">range</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a><span>)</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-40">
<div class="comment"><p>Get the text of this document. A substring can be retrieved by providing
a range. The range will be <a href="#TextDocument.validateRange">adjusted</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">range</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>Include only the text included by the range.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The text inside the provided range or the entire text.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TextDocument"></a><span class="code-item" id=15>TextDocument</span> (cont. 5)

<a name="TextDocument.getWordRangeAtPosition"></a><span class="ts" id=43 data-target="#details-43" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">getWordRangeAtPosition</span><span>(</span><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">regex</span><span>?</span><span>: </span><span class="type-ref-ts">RegExp</span><span>)</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-43">
<div class="comment"><p>Get a word-range at the given position. By default words are defined by
common separators, like space, -, _, etc. In addition, per language custom
[word definitions] can be defined. It
is also possible to provide a custom regular expression.</p>
<ul>
<li><em>Note 1:</em> A custom regular expression must not match the empty string and
if it does, it will be ignored.</li>
<li><em>Note 2:</em> A custom regular expression will fail to match multiline strings
and in the name of speed regular expressions should not match words with
spaces. Use <a href="#TextLine.text">TextLine.text</a> for more complex, non-wordy, scenarios.</li>
</ul>
<p>The position will be <a href="#TextDocument.validatePosition">adjusted</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>A position.</p>
</div></td></tr>
<tr><td><span class="ident">regex</span><span>?</span><span>: </span><span class="type-ref-ts">RegExp</span></td><td><div class="comment"><p>Optional regular expression that describes what a word is.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
