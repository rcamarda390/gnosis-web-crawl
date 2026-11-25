---
title: "VS Code API: <a name=\"TestItemCollection\"></a><span class=\"code-item\" id=4604>TestItemCollection</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestItemCollection\"></a><span class=\"code-item\" id=4604>TestItemCollection</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-608.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-610.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestItemCollection"></a><span class="code-item" id=4604>TestItemCollection</span> (cont. 2).

## <a name="TestItemCollection"></a><span class="code-item" id=4604>TestItemCollection</span> (cont. 2)

<a name="TestItemCollection.forEach"></a><span class="ts" id=4610 data-target="#details-4610" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">forEach</span><span>(</span><span class="ident">callback</span><span>: </span>(item: <a class="type-ref" href="#TestItem">TestItem</a>, collection: <a class="type-ref" href="#TestItemCollection">TestItemCollection</a>) =&gt; <span class="type-intrinsic">unknown</span>, <span class="ident">thisArg</span><span>?</span><span>: </span><span class="type-intrinsic">any</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4610">
<div class="comment"><p>Iterate over each entry in this collection.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">callback</span><span>: </span>(item: <a class="type-ref" href="#TestItem">TestItem</a>, collection: <a class="type-ref" href="#TestItemCollection">TestItemCollection</a>) =&gt; <span class="type-intrinsic">unknown</span></td><td><div class="comment"><p>Function to execute for each entry.</p>
</div></td></tr>
<tr><td><span class="ident">thisArg</span><span>?</span><span>: </span><span class="type-intrinsic">any</span></td><td><div class="comment"><p>The <code>this</code> context used when invoking the handler function.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TestItemCollection"></a><span class="code-item" id=4604>TestItemCollection</span> (cont. 3)

<a name="TestItemCollection.get"></a><span class="ts" id=4624 data-target="#details-4624" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">get</span><span>(</span><span class="ident">itemId</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a></span>
<div class="details collapse" id="details-4624">
<div class="comment"><p>Efficiently gets a test item by ID, if it exists, in the children.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">itemId</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Item ID to get.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TestItem">TestItem</a></td><td><div class="comment"><p>The found item or undefined if it does not exist.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TestItemCollection"></a><span class="code-item" id=4604>TestItemCollection</span> (cont. 4)

<a name="TestItemCollection.replace"></a><span class="ts" id=4607 data-target="#details-4607" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">replace</span><span>(</span><span class="ident">items</span><span>: </span>readonly <a class="type-ref" href="#TestItem">TestItem</a>[]<span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-4607">
<div class="comment"><p>Replaces the items stored by the collection.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">items</span><span>: </span>readonly <a class="type-ref" href="#TestItem">TestItem</a>[]</td><td><div class="comment"><p>Items to store.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
