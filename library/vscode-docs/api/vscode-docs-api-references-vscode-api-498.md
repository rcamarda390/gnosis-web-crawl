---
title: "VS Code API: <a name=\"RelativePattern\"></a><span class=\"code-item\" id=573>RelativePattern</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"RelativePattern\"></a><span class=\"code-item\" id=573>RelativePattern</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-497.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-499.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="RelativePattern"></a><span class="code-item" id=573>RelativePattern</span> (cont. 5).

## <a name="RelativePattern"></a><span class="code-item" id=573>RelativePattern</span> (cont. 5)

<a name="RelativePattern.pattern"></a><span class="ts" id=580 data-target="#details-580" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">pattern</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-580">
<div class="comment"><p>A file glob pattern like <code>*.{ts,js}</code> that will be matched on file paths
relative to the base path.</p>
<p>Example: Given a base of <code>/home/work/folder</code> and a file path of <code>/home/work/folder/index.js</code>,
the file glob pattern will match on <code>index.js</code>.</p>
</div>
</div>

## <a name="RenameProvider"></a><span class="code-item" id=1073>RenameProvider</span>

<div class="comment"><p>The rename provider interface defines the contract between extensions and
the <a href="https://code.visualstudio.com/docs/editor/editingevolved#_rename-symbol">rename</a>-feature.</p>
</div>

#### Methods

## <a name="RenameProvider"></a><span class="code-item" id=1073>RenameProvider</span> (cont. 1)

<a name="RenameProvider.prepareRename"></a><span class="ts" id=1081 data-target="#details-1081" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">prepareRename</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Range">Range</a> &#124; {placeholder: <span class="type-intrinsic">string</span>, range: <a class="type-ref" href="#Range">Range</a>}&gt;</span>
<div class="details collapse" id="details-1081">
<div class="comment"><p>Optional function for resolving and validating a position <em>before</em> running rename. The result can
be a range or a range and a placeholder text. The placeholder text should be the identifier of the symbol
which is being renamed - when omitted the text in the returned range is used.</p>
<p><em>Note:</em> This function should throw an error or return a rejected thenable when the provided location
doesn&#39;t allow for a rename.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which rename will be invoked.</p>
</div></td></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The position at which rename will be invoked.</p>
</div></td></tr>

## <a name="RenameProvider"></a><span class="code-item" id=1073>RenameProvider</span> (cont. 2)

<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Range">Range</a> &#124; {placeholder: <span class="type-intrinsic">string</span>, range: <a class="type-ref" href="#Range">Range</a>}&gt;</td><td><div class="comment"><p>The range or range and placeholder text of the identifier that is to be renamed. The lack of a result can signaled by returning <code>undefined</code> or <code>null</code>.</p>
</div></td></tr>
</table>
</div>
</div>
