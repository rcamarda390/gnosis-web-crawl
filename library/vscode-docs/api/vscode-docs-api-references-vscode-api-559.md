---
title: "VS Code API: <a name=\"TaskFilter\"></a><span class=\"code-item\" id=2272>TaskFilter</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TaskFilter\"></a><span class=\"code-item\" id=2272>TaskFilter</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-558.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-560.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TaskFilter"></a><span class="code-item" id=2272>TaskFilter</span>.

## <a name="TaskFilter"></a><span class="code-item" id=2272>TaskFilter</span>

<div class="comment"><p>A task filter denotes tasks by their version and types</p>
</div>

#### Properties

<a name="TaskFilter.type"></a><span class="ts" id=2274 data-target="#details-2274" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">type</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2274">
<div class="comment"><p>The task type to return;</p>
</div>
</div>

<a name="TaskFilter.version"></a><span class="ts" id=2273 data-target="#details-2273" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">version</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2273">
<div class="comment"><p>The task version as used in the tasks.json file.
The string support the package.json semver notation.</p>
</div>
</div>

## <a name="TaskGroup"></a><span class="code-item" id=2142>TaskGroup</span>

<div class="comment"><p>A grouping for tasks. The editor by default supports the
&#39;Clean&#39;, &#39;Build&#39;, &#39;RebuildAll&#39; and &#39;Test&#39; group.</p>
</div>

#### Static

<a name="TaskGroup.Build"></a><span class="ts" id=2144 data-target="#details-2144" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Build</span><span>: </span><a class="type-ref" href="#TaskGroup">TaskGroup</a></span>
<div class="details collapse" id="details-2144">
<div class="comment"><p>The build task group;</p>
</div>
</div>

<a name="TaskGroup.Clean"></a><span class="ts" id=2143 data-target="#details-2143" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Clean</span><span>: </span><a class="type-ref" href="#TaskGroup">TaskGroup</a></span>
<div class="details collapse" id="details-2143">
<div class="comment"><p>The clean task group;</p>
</div>
</div>

<a name="TaskGroup.Rebuild"></a><span class="ts" id=2145 data-target="#details-2145" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Rebuild</span><span>: </span><a class="type-ref" href="#TaskGroup">TaskGroup</a></span>
<div class="details collapse" id="details-2145">
<div class="comment"><p>The rebuild all task group;</p>
</div>
</div>

<a name="TaskGroup.Test"></a><span class="ts" id=2146 data-target="#details-2146" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Test</span><span>: </span><a class="type-ref" href="#TaskGroup">TaskGroup</a></span>
<div class="details collapse" id="details-2146">
<div class="comment"><p>The test all task group;</p>
</div>
</div>

#### Properties

## <a name="TaskGroup"></a><span class="code-item" id=2142>TaskGroup</span> (cont. 1)

<a name="TaskGroup.id"></a><span class="ts" id=2152 data-target="#details-2152" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2152">
<div class="comment"><p>The ID of the task group. Is one of TaskGroup.Clean.id, TaskGroup.Build.id, TaskGroup.Rebuild.id, or TaskGroup.Test.id.</p>
</div>
</div>

<a name="TaskGroup.isDefault"></a><span class="ts" id=2151 data-target="#details-2151" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isDefault</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2151">
<div class="comment"><p>Whether the task that is part of this group is the default for the group.
This property cannot be set through API, and is controlled by a user&#39;s task configurations.</p>
</div>
</div>
