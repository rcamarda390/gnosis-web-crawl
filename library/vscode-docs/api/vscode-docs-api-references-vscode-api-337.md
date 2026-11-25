---
title: "VS Code API: <a name=\"ImplementationProvider\"></a><span class=\"code-item\" id=681>ImplementationProvider</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ImplementationProvider\"></a><span class=\"code-item\" id=681>ImplementationProvider</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-336.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-338.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ImplementationProvider"></a><span class="code-item" id=681>ImplementationProvider</span>.

## <a name="ImplementationProvider"></a><span class="code-item" id=681>ImplementationProvider</span>

<div class="comment"><p>The implementation provider interface defines the contract between extensions and
the go to implementation feature.</p>
</div>

#### Methods

<a name="ImplementationProvider.provideImplementation"></a><span class="ts" id=683 data-target="#details-683" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideImplementation</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Definition">Definition</a> &#124; <a class="type-ref" href="#LocationLink">LocationLink</a>[]&gt;</span>
<div class="details collapse" id="details-683">
<div class="comment"><p>Provide the implementations of the symbol at the given position and document.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document in which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">position</span><span>: </span><a class="type-ref" href="#Position">Position</a></td><td><div class="comment"><p>The position at which the command was invoked.</p>
</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>

## <a name="ImplementationProvider"></a><span class="code-item" id=681>ImplementationProvider</span> (cont. 1)

<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#Definition">Definition</a> &#124; <a class="type-ref" href="#LocationLink">LocationLink</a>[]&gt;</td><td><div class="comment"><p>A definition or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code> or <code>null</code>.</p>
</div></td></tr>
</table>
</div>
</div>
