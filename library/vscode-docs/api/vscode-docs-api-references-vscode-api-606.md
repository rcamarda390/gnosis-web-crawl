---
title: "VS Code API: <a name=\"TestItem\"></a><span class=\"code-item\" id=4626>TestItem</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestItem\"></a><span class=\"code-item\" id=4626>TestItem</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-605.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-607.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestItem"></a><span class="code-item" id=4626>TestItem</span>.

## <a name="TestItem"></a><span class="code-item" id=4626>TestItem</span>

<div class="comment"><p>An item shown in the &quot;test explorer&quot; view.</p>
<p>A <code>TestItem</code> can represent either a test suite or a test itself, since
they both have similar capabilities.</p>
</div>

#### Properties

<a name="TestItem.busy"></a><span class="ts" id=4633 data-target="#details-4633" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">busy</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4633">
<div class="comment"><p>Controls whether the item is shown as &quot;busy&quot; in the Test Explorer view.
This is useful for showing status while discovering children.</p>
<p>Defaults to <code>false</code>.</p>
</div>
</div>

<a name="TestItem.canResolveChildren"></a><span class="ts" id=4632 data-target="#details-4632" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">canResolveChildren</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4632">
<div class="comment"><p>Indicates whether this test item may have children discovered by resolving.</p>
<p>If true, this item is shown as expandable in the Test Explorer view and
expanding the item will cause <a href="#TestController.resolveHandler">TestController.resolveHandler</a>
to be invoked with the item.</p>
<p>Default to <code>false</code>.</p>
</div>
</div>

<a name="TestItem.children"></a><span class="ts" id=4629 data-target="#details-4629" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">children</span><span>: </span><a class="type-ref" href="#TestItemCollection">TestItemCollection</a></span>
<div class="details collapse" id="details-4629">
<div class="comment"><p>The children of this test item. For a test suite, this may contain the
individual test cases or nested suites.</p>
</div>
</div>

## <a name="TestItem"></a><span class="code-item" id=4626>TestItem</span> (cont. 1)

<a name="TestItem.description"></a><span class="ts" id=4635 data-target="#details-4635" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">description</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4635">
<div class="comment"><p>Optional description that appears next to the label.</p>
</div>
</div>

<a name="TestItem.error"></a><span class="ts" id=4638 data-target="#details-4638" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">error</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-4638">
<div class="comment"><p>Optional error encountered while loading the test.</p>
<p>Note that this is not a test result and should only be used to represent errors in
test discovery, such as syntax errors.</p>
</div>
</div>

<a name="TestItem.id"></a><span class="ts" id=4627 data-target="#details-4627" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4627">
<div class="comment"><p>Identifier for the <code>TestItem</code>. This is used to correlate
test results and tests in the document with those in the workspace
(test explorer). This cannot change for the lifetime of the <code>TestItem</code>,
and must be unique among its parent&#39;s direct children.</p>
</div>
</div>
