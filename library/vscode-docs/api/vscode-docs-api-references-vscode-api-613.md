---
title: "VS Code API: <a name=\"TestMessageStackFrame\"></a><span class=\"code-item\" id=4639>TestMessageStackFrame</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestMessageStackFrame\"></a><span class=\"code-item\" id=4639>TestMessageStackFrame</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-612.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-614.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestMessageStackFrame"></a><span class="code-item" id=4639>TestMessageStackFrame</span> (cont. 1).

## <a name="TestMessageStackFrame"></a><span class="code-item" id=4639>TestMessageStackFrame</span> (cont. 1)

<a name="TestMessageStackFrame.label"></a><span class="ts" id=4647 data-target="#details-4647" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4647">
<div class="comment"><p>The name of the stack frame, typically a method or function name.</p>
</div>
</div>

<a name="TestMessageStackFrame.position"></a><span class="ts" id=4646 data-target="#details-4646" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">position</span><span>?</span><span>: </span><a class="type-ref" href="#Position">Position</a></span>
<div class="details collapse" id="details-4646">
<div class="comment"><p>Position of the stack frame within the file.</p>
</div>
</div>

<a name="TestMessageStackFrame.uri"></a><span class="ts" id=4645 data-target="#details-4645" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">uri</span><span>?</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-4645">
<div class="comment"><p>The location of this stack frame. This should be provided as a URI if the
location of the call frame can be accessed by the editor.</p>
</div>
</div>

## <a name="TestRun"></a><span class="code-item" id=4566>TestRun</span>

<div class="comment"><p>A TestRun represents an in-progress or completed test run and
provides methods to report the state of individual tests in the run.</p>
</div>

#### Events

<a name="TestRun.onDidDispose"></a><span class="ts" id=4603 data-target="#details-4603" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidDispose</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<span class="type-intrinsic">void</span>&gt;</span>
<div class="details collapse" id="details-4603">
<div class="comment"><p>An event fired when the editor is no longer interested in data
associated with the test run.</p>
</div>
</div>

#### Properties

<a name="TestRun.isPersisted"></a><span class="ts" id=4569 data-target="#details-4569" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isPersisted</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4569">
<div class="comment"><p>Whether the test run will be persisted across reloads by the editor.</p>
</div>
</div>

<a name="TestRun.name"></a><span class="ts" id=4567 data-target="#details-4567" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4567">
<div class="comment"><p>The human-readable name of the run. This can be used to
disambiguate multiple sets of results in a test run. It is useful if
tests are run across multiple platforms, for example.</p>
</div>
</div>
