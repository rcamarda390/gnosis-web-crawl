---
title: "VS Code API: <a name=\"TestRunRequest\"></a><span class=\"code-item\" id=4553>TestRunRequest</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestRunRequest\"></a><span class=\"code-item\" id=4553>TestRunRequest</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-623.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-625.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestRunRequest"></a><span class="code-item" id=4553>TestRunRequest</span> (cont. 3).

## <a name="TestRunRequest"></a><span class="code-item" id=4553>TestRunRequest</span> (cont. 3)

<a name="TestRunRequest.include"></a><span class="ts" id=4561 data-target="#details-4561" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">include</span><span>: </span>readonly <a class="type-ref" href="#TestItem">TestItem</a>[]</span>
<div class="details collapse" id="details-4561">
<div class="comment"><p>A filter for specific tests to run. If given, the extension should run
all of the included tests and all their children, excluding any tests
that appear in <a href="#TestRunRequest.exclude">TestRunRequest.exclude</a>. If this property is
undefined, then the extension should simply run all tests.</p>
<p>The process of running tests should resolve the children of any test
items who have not yet been resolved.</p>
</div>
</div>

<a name="TestRunRequest.preserveFocus"></a><span class="ts" id=4565 data-target="#details-4565" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">preserveFocus</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4565">
<div class="comment"><p>Controls how test Test Results view is focused.  If true, the editor
will keep the maintain the user&#39;s focus. If false, the editor will
prefer to move focus into the Test Results view, although
this may be configured by users.</p>
</div>
</div>

<a name="TestRunRequest.profile"></a><span class="ts" id=4563 data-target="#details-4563" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">profile</span><span>: </span><a class="type-ref" href="#TestRunProfile">TestRunProfile</a></span>
<div class="details collapse" id="details-4563">
<div class="comment"><p>The profile used for this request. This will always be defined
for requests issued from the editor UI, though extensions may
programmatically create requests not associated with any profile.</p>
</div>
</div>

## <a name="TestTag"></a><span class="code-item" id=4479>TestTag</span>

<div class="comment"><p>Tags can be associated with <a href="#TestItem">TestItems</a> and
<a href="#TestRunProfile">TestRunProfiles</a>. A profile with a tag can only
execute tests that include that tag in their <a href="#TestItem.tags">TestItem.tags</a> array.</p>
</div>

#### Constructors

<a name="TestTag.TestTag"></a><span class="ts" id=4481 data-target="#details-4481" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">TestTag</span><span>(</span><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span><span>)</span><span>: </span><a class="type-ref" href="#TestTag">TestTag</a></span>
<div class="details collapse" id="details-4481">
<div class="comment"><p>Creates a new TestTag instance.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></td><td><div class="comment"><p>ID of the test tag.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#TestTag">TestTag</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="TestTag.id"></a><span class="ts" id=4483 data-target="#details-4483" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4483">
<div class="comment"><p>ID of the test tag. <code>TestTag</code> instances with the same ID are considered
to be identical.</p>
</div>
</div>
