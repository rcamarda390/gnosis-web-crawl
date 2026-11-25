---
title: "VS Code API: <a name=\"TestItemCollection\"></a><span class=\"code-item\" id=4604>TestItemCollection</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestItemCollection\"></a><span class=\"code-item\" id=4604>TestItemCollection</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-607.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-609.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestItemCollection"></a><span class="code-item" id=4604>TestItemCollection</span>.

## <a name="TestItemCollection"></a><span class="code-item" id=4604>TestItemCollection</span>

<div class="comment"><p>Collection of test items, found in <a href="#TestItem.children">TestItem.children</a> and
<a href="#TestController.items">TestController.items</a>.</p>
</div>

#### Properties

<a name="TestItemCollection.size"></a><span class="ts" id=4605 data-target="#details-4605" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">size</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-4605">
<div class="comment"><p>Gets the number of items in the collection.</p>
</div>
</div>

#### Methods

<a name="TestItemCollection.add"></a><span class="ts" id=4618 data-target="#details-4618" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">add</span><span>(</span><span class="ident">item</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4618">
<div class="comment"><p>Adds the test item to the children. If an item with the same ID already
exists, it&#39;ll be replaced.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">item</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a></td><td><div class="comment"><p>Item to add.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TestItemCollection"></a><span class="code-item" id=4604>TestItemCollection</span> (cont. 1)

<a name="TestItemCollection.delete"></a><span class="ts" id=4621 data-target="#details-4621" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">delete</span><span>(</span><span class="ident">itemId</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4621">
<div class="comment"><p>Removes a single test item from the collection.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">itemId</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Item ID to delete.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
