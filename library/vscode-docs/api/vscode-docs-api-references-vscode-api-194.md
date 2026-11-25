---
title: "VS Code API: <a name=\"CompletionItemKind\"></a><span class=\"code-item\" id=1231>CompletionItemKind</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"CompletionItemKind\"></a><span class=\"code-item\" id=1231>CompletionItemKind</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-193.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-195.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="CompletionItemKind"></a><span class="code-item" id=1231>CompletionItemKind</span> (cont. 5).

## <a name="CompletionItemKind"></a><span class="code-item" id=1231>CompletionItemKind</span> (cont. 5)

<a name="CompletionItemKind.TypeParameter"></a><span class="ts" id=1256 data-target="#details-1256" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TypeParameter</span><span>: </span><span class="type-literal">24</span></span>
<div class="details collapse" id="details-1256">
<div class="comment"><p>The <code>TypeParameter</code> completion item kind.</p>
</div>
</div>

<a name="CompletionItemKind.User"></a><span class="ts" id=1257 data-target="#details-1257" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">User</span><span>: </span><span class="type-literal">25</span></span>
<div class="details collapse" id="details-1257">
<div class="comment"><p>The <code>User</code> completion item kind.</p>
</div>
</div>

<a name="CompletionItemKind.Issue"></a><span class="ts" id=1258 data-target="#details-1258" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Issue</span><span>: </span><span class="type-literal">26</span></span>
<div class="details collapse" id="details-1258">
<div class="comment"><p>The <code>Issue</code> completion item kind.</p>
</div>
</div>

## <a name="CompletionItemLabel"></a><span class="code-item" id=1227>CompletionItemLabel</span>

<div class="comment"><p>A structured label for a <a href="#CompletionItem">completion item</a>.</p>
</div>

#### Properties

<a name="CompletionItemLabel.description"></a><span class="ts" id=1230 data-target="#details-1230" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">description</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1230">
<div class="comment"><p>An optional string which is rendered less prominently after <a href="#CompletionItemLabel.detail">CompletionItemLabel.detail</a>. Should be used
for fully qualified names or file path.</p>
</div>
</div>

<a name="CompletionItemLabel.detail"></a><span class="ts" id=1229 data-target="#details-1229" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">detail</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1229">
<div class="comment"><p>An optional string which is rendered less prominently directly after <a href="#CompletionItemLabel.label">label</a>,
without any spacing. Should be used for function signatures or type annotations.</p>
</div>
</div>

<a name="CompletionItemLabel.label"></a><span class="ts" id=1228 data-target="#details-1228" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1228">
<div class="comment"><p>The label of this completion item.</p>
<p>By default this is also the text that is inserted when this completion is selected.</p>
</div>
</div>

## <a name="CompletionItemProvider"></a><span class="code-item" id=1300>CompletionItemProvider&lt;T&gt;</span>

<div class="comment"><p>The completion item provider interface defines the contract between extensions and
<a href="https://code.visualstudio.com/docs/editor/intellisense">IntelliSense</a>.</p>
<p>Providers can delay the computation of the <a href="#CompletionItem.detail">detail</a>
and <a href="#CompletionItem.documentation">documentation</a> properties by implementing the
<a href="#CompletionItemProvider.resolveCompletionItem">resolveCompletionItem</a>-function. However, properties that
are needed for the initial sorting and filtering, like <code>sortText</code>, <code>filterText</code>, <code>insertText</code>, and <code>range</code>, must
not be changed during resolve.</p>
<p>Providers are asked for completions either explicitly by a user gesture or -depending on the configuration-
implicitly when typing words or trigger characters.</p>
</div>

#### Methods
