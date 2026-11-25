---
title: "VS Code API: <a name=\"InlineValuesProvider\"></a><span class=\"code-item\" id=779>InlineValuesProvider</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"InlineValuesProvider\"></a><span class=\"code-item\" id=779>InlineValuesProvider</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-349.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-351.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="InlineValuesProvider"></a><span class="code-item" id=779>InlineValuesProvider</span> (cont. 1).

## <a name="InlineValuesProvider"></a><span class="code-item" id=779>InlineValuesProvider</span> (cont. 1)

<a name="InlineValuesProvider.provideInlineValues"></a><span class="ts" id=782 data-target="#details-782" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideInlineValues</span><span>(</span><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a>, <span class="ident">viewPort</span><span>: </span><a class="type-ref" href="#Range">Range</a>, <span class="ident">context</span><span>: </span><a class="type-ref" href="#InlineValueContext">InlineValueContext</a>, <span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#InlineValue">InlineValue</a>[]&gt;</span>
<div class="details collapse" id="details-782">
<div class="comment"><p>Provide &quot;inline value&quot; information for a given document and range.
The editor calls this method whenever debugging stops in the given document.
The returned inline values information is rendered in the editor at the end of lines.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">document</span><span>: </span><a class="type-ref" href="#TextDocument">TextDocument</a></td><td><div class="comment"><p>The document for which the inline values information is needed.</p>
</div></td></tr>
<tr><td><span class="ident">viewPort</span><span>: </span><a class="type-ref" href="#Range">Range</a></td><td><div class="comment"><p>The visible document range for which inline values should be computed.</p>
</div></td></tr>
<tr><td><span class="ident">context</span><span>: </span><a class="type-ref" href="#InlineValueContext">InlineValueContext</a></td><td><div class="comment"><p>A bag containing contextual information like the current location.</p>

## <a name="InlineValuesProvider"></a><span class="code-item" id=779>InlineValuesProvider</span> (cont. 2)

</div></td></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#InlineValue">InlineValue</a>[]&gt;</td><td><div class="comment"><p>An array of InlineValueDescriptors or a thenable that resolves to such. The lack of a result can be
signaled by returning <code>undefined</code> or <code>null</code>.</p>
</div></td></tr>
</table>
</div>
</div>
