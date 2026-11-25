---
title: "VS Code API: <a name=\"TaskDefinition\"></a><span class=\"code-item\" id=2153>TaskDefinition</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TaskDefinition\"></a><span class=\"code-item\" id=2153>TaskDefinition</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-557.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-559.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TaskDefinition"></a><span class="code-item" id=2153>TaskDefinition</span>.

## <a name="TaskDefinition"></a><span class="code-item" id=2153>TaskDefinition</span>

<div class="comment"><p>A structure that defines a task kind in the system.
The value must be JSON-stringifyable.</p>
</div>

#### Properties

<a name="TaskDefinition.type"></a><span class="ts" id=2154 data-target="#details-2154" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">type</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2154">
<div class="comment"><p>The task definition describing the task provided by an extension.
Usually a task provider defines more properties to identify
a task. They need to be defined in the package.json of the
extension under the &#39;taskDefinitions&#39; extension point. The npm
task definition for example looks like this</p>
<pre class="shiki" data-lang="typescript" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">interface</span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99"> NpmTaskDefinition</span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF"> extends</span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99"> TaskDefinition</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">  script</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99">string</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">;</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">}</span></span>
<span class="line"></span></code></pre>
<p>Note that type identifier starting with a &#39;$&#39; are reserved for internal
usages and shouldn&#39;t be used by extensions.</p>
</div>
</div>

## <a name="TaskEndEvent"></a><span class="code-item" id=2264>TaskEndEvent</span>

<div class="comment"><p>An event signaling the end of an executed task.</p>
<p>This interface is not intended to be implemented.</p>
</div>

#### Properties

<a name="TaskEndEvent.execution"></a><span class="ts" id=2265 data-target="#details-2265" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">execution</span><span>: </span><a class="type-ref" href="#TaskExecution">TaskExecution</a></span>
<div class="details collapse" id="details-2265">
<div class="comment"><p>The task item representing the task that finished.</p>
</div>
</div>

## <a name="TaskExecution"></a><span class="code-item" id=2258>TaskExecution</span>

<div class="comment"><p>An object representing an executed Task. It can be used
to terminate a task.</p>
<p>This interface is not intended to be implemented.</p>
</div>

#### Properties

<a name="TaskExecution.task"></a><span class="ts" id=2259 data-target="#details-2259" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">task</span><span>: </span><a class="type-ref" href="#Task">Task</a></span>
<div class="details collapse" id="details-2259">
<div class="comment"><p>The task that got started.</p>
</div>
</div>

#### Methods

<a name="TaskExecution.terminate"></a><span class="ts" id=2261 data-target="#details-2261" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">terminate</span><span>(</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-2261">
<div class="comment"><p>Terminates the task execution.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>
