---
title: "VS Code API: <a name=\"TypeHierarchyItem\"></a><span class=\"code-item\" id=1513>TypeHierarchyItem</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TypeHierarchyItem\"></a><span class=\"code-item\" id=1513>TypeHierarchyItem</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-680.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-682.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TypeHierarchyItem"></a><span class="code-item" id=1513>TypeHierarchyItem</span> (cont. 2).

## <a name="TypeHierarchyItem"></a><span class="code-item" id=1513>TypeHierarchyItem</span> (cont. 2)

<a name="TypeHierarchyItem.range"></a><span class="ts" id=1527 data-target="#details-1527" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-1527">
<div class="comment"><p>The range enclosing this symbol not including leading/trailing whitespace
but everything else, e.g. comments and code.</p>
</div>
</div>

<a name="TypeHierarchyItem.selectionRange"></a><span class="ts" id=1528 data-target="#details-1528" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">selectionRange</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-1528">
<div class="comment"><p>The range that should be selected and revealed when this symbol is being
picked, e.g. the name of a class. Must be contained by the <a href="#TypeHierarchyItem.range">range</a>-property.</p>
</div>
</div>

<a name="TypeHierarchyItem.tags"></a><span class="ts" id=1524 data-target="#details-1524" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tags</span><span>?</span><span>: </span>readonly <a class="type-ref" href="#SymbolTag">SymbolTag</a>[]</span>
<div class="details collapse" id="details-1524">
<div class="comment"><p>Tags for this item.</p>
</div>
</div>

<a name="TypeHierarchyItem.uri"></a><span class="ts" id=1526 data-target="#details-1526" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-1526">
<div class="comment"><p>The resource identifier of this item.</p>
</div>
</div>

## <a name="TypeHierarchyProvider"></a><span class="code-item" id=1529>TypeHierarchyProvider</span>

<div class="comment"><p>The type hierarchy provider interface describes the contract between extensions
and the type hierarchy feature.</p>
</div>

#### Methods
