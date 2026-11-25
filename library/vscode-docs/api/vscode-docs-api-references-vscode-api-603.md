---
title: "VS Code API: <a name=\"TestController\"></a><span class=\"code-item\" id=4514>TestController</span> (cont. 6)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestController\"></a><span class=\"code-item\" id=4514>TestController</span> (cont. 6)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-602.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-604.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestController"></a><span class="code-item" id=4514>TestController</span> (cont. 6).

## <a name="TestController"></a><span class="code-item" id=4514>TestController</span> (cont. 6)

<a name="TestController.createTestItem"></a><span class="ts" id=4544 data-target="#details-4544" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createTestItem</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">uri</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a><span>)</span><span>: </span><a class="type-ref" href="#TestItem">TestItem</a></span>
<div class="details collapse" id="details-4544">
<div class="comment"><p>Creates a new managed <a href="#TestItem">TestItem</a> instance. It can be added into
the <a href="#TestItem.children">TestItem.children</a> of an existing item, or into the
<a href="#TestController.items">TestController.items</a>.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Identifier for the TestItem. The test item&#39;s ID must be unique
in the <a href="#TestItemCollection">TestItemCollection</a> it&#39;s added to.</p>
</div></td></tr>
<tr><td><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>Human-readable label of the test item.</p>
</div></td></tr>
<tr><td><span class="ident">uri</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></td><td><div class="comment"><p>URI this TestItem is associated with. May be a file or directory.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TestItem">TestItem</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="TestController"></a><span class="code-item" id=4514>TestController</span> (cont. 7)

<a name="TestController.createTestRun"></a><span class="ts" id=4539 data-target="#details-4539" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">createTestRun</span><span>(</span><span class="ident">request</span><span>: </span><a class="type-ref" href="#TestRunRequest">TestRunRequest</a>, <span class="ident">name</span><span>?</span><span>: </span><span class="type-intrinsic">string</span>, <span class="ident">persist</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><a class="type-ref" href="#TestRun">TestRun</a></span>
<div class="details collapse" id="details-4539">
<div class="comment"><p>Creates a <a href="#TestRun">TestRun</a>. This should be called by the
<a href="#TestRunProfile">TestRunProfile</a> when a request is made to execute tests, and may
also be called if a test run is detected externally. Once created, tests
that are included in the request will be moved into the queued state.</p>
<p>All runs created using the same <code>request</code> instance will be grouped
together. This is useful if, for example, a single suite of tests is
run on multiple platforms.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">request</span><span>: </span><a class="type-ref" href="#TestRunRequest">TestRunRequest</a></td><td><div class="comment"><p>Test run request. Only tests inside the <code>include</code> may be
modified, and tests in its <code>exclude</code> are ignored.</p>
</div></td></tr>
<tr><td><span class="ident">name</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>The human-readable name of the run. This can be used to
disambiguate multiple sets of results in a test run. It is useful if
tests are run across multiple platforms, for example.</p>
</div></td></tr>
