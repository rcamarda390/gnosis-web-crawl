---
title: "VS Code API: <a name=\"ReferenceContext\"></a><span class=\"code-item\" id=883>ReferenceContext</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ReferenceContext\"></a><span class=\"code-item\" id=883>ReferenceContext</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-494.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-496.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ReferenceContext"></a><span class="code-item" id=883>ReferenceContext</span>.

## <a name="ReferenceContext"></a><span class="code-item" id=883>ReferenceContext</span>

<div class="comment"><p>Value-object that contains additional information when
requesting references.</p>
</div>

#### Properties

<a name="ReferenceContext.includeDeclaration"></a><span class="ts" id=884 data-target="#details-884" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">includeDeclaration</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-884">
<div class="comment"><p>Include the declaration of the current symbol.</p>
</div>
</div>

## <a name="ReferenceProvider"></a><span class="code-item" id=885>ReferenceProvider</span>

<div class="comment"><p>The reference provider interface defines the contract between extensions and
the <a href="https://code.visualstudio.com/docs/editor/editingevolved#_peek">find references</a>-feature.</p>
</div>

#### Methods

## <a name="ReferenceProvider"></a><span class="code-item" id=885>ReferenceProvider</span> (cont. 1)

<a name="ReferenceProvider.provideReferences"></a><span class="ts" id=887 data-target="#details-887" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideReferences</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">context</span><span>: </span><a class="type-ref" href="#ReferenceContext">ReferenceContext</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Location">Location</a>[]&gt;</span>
<div class="details collapse" id="details-887">
<div class="comment"><p>Provide a set of project-wide references for the given position and document.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The position at which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">context</span><span>: </span><a class="type-ref" href="#ReferenceContext">ReferenceContext</a></td><td><div class="comment"><p>Additional information about the references request.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>

## <a name="ReferenceProvider"></a><span class="code-item" id=885>ReferenceProvider</span> (cont. 2)

<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Location">Location</a>[]&gt;</td><td><div class="comment"><p>An array of locations or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code>, <code>null</code>, or an empty array.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="RelativePattern"></a><span class="code-item" id=573>RelativePattern</span>

<div class="comment"><p>A relative pattern is a helper to construct glob patterns that are matched
relatively to a base file path. The base path can either be an absolute file
path as string or uri or a <a href="#WorkspaceFolder">workspace folder</a>, which is the
preferred way of creating the relative pattern.</p>
</div>

#### Constructors
