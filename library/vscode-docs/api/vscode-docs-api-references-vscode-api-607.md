---
title: "VS Code API: <a name=\"TestItem\"></a><span class=\"code-item\" id=4626>TestItem</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestItem\"></a><span class=\"code-item\" id=4626>TestItem</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-606.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-608.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestItem"></a><span class="code-item" id=4626>TestItem</span> (cont. 2).

## <a name="TestItem"></a><span class="code-item" id=4626>TestItem</span> (cont. 2)

<a name="TestItem.label"></a><span class="ts" id=4634 data-target="#details-4634" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4634">
<div class="comment"><p>Display name describing the test case.</p>
</div>
</div>

<a name="TestItem.parent"></a><span class="ts" id=4630 data-target="#details-4630" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">parent</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a></span>
<div class="details collapse" id="details-4630">
<div class="comment"><p>The parent of this item. It&#39;s set automatically, and is undefined
top-level items in the <a href="#TestController.items">TestController.items</a> and for items that
aren&#39;t yet included in another item&#39;s <a href="#TestItem.children">children</a>.</p>
</div>
</div>

<a name="TestItem.range"></a><span class="ts" id=4637 data-target="#details-4637" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">range</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-4637">
<div class="comment"><p>Location of the test item in its <a href="#TestItem.uri">uri</a>.</p>
<p>This is only meaningful if the <code>uri</code> points to a file.</p>
</div>
</div>

<a name="TestItem.sortText"></a><span class="ts" id=4636 data-target="#details-4636" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">sortText</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4636">
<div class="comment"><p>A string that should be used when comparing this item
with other items. When <code>falsy</code> the <a href="#TestItem.label">label</a>
is used.</p>
</div>
</div>

## <a name="TestItem"></a><span class="code-item" id=4626>TestItem</span> (cont. 3)

<a name="TestItem.tags"></a><span class="ts" id=4631 data-target="#details-4631" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tags</span><span>: </span>readonly <a class="type-ref" href="#TestTag">TestTag</a>[]</span>
<div class="details collapse" id="details-4631">
<div class="comment"><p>Tags associated with this test item. May be used in combination with
<a href="#TestRunProfile.tag">tags</a>, or simply as an organizational feature.</p>
</div>
</div>

<a name="TestItem.uri"></a><span class="ts" id=4628 data-target="#details-4628" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4628">
<div class="comment"><p>URI this <code>TestItem</code> is associated with. May be a file or directory.</p>
</div>
</div>
