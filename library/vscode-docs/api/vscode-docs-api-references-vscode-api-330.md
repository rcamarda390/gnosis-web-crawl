---
title: "VS Code API: <a name=\"FunctionBreakpoint\"></a><span class=\"code-item\" id=4208>FunctionBreakpoint</span> (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"FunctionBreakpoint\"></a><span class=\"code-item\" id=4208>FunctionBreakpoint</span> (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-329.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-331.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="FunctionBreakpoint"></a><span class="code-item" id=4208>FunctionBreakpoint</span> (cont. 3).

## <a name="FunctionBreakpoint"></a><span class="code-item" id=4208>FunctionBreakpoint</span> (cont. 3)

<a name="FunctionBreakpoint.id"></a><span class="ts" id=4217 data-target="#details-4217" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4217">
<div class="comment"><p>The unique ID of the breakpoint.</p>
</div>
</div>

<a name="FunctionBreakpoint.logMessage"></a><span class="ts" id=4221 data-target="#details-4221" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">logMessage</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4221">
<div class="comment"><p>An optional message that gets logged when this breakpoint is hit. Embedded expressions within {} are interpolated by the debug adapter.</p>
</div>
</div>

## <a name="GlobalEnvironmentVariableCollection"></a><span class="code-item" id=3139>GlobalEnvironmentVariableCollection</span>

<div class="comment"><p>A collection of mutations that an extension can apply to a process environment. Applies to all scopes.</p>
</div>

#### Properties

<a name="GlobalEnvironmentVariableCollection.description"></a><span class="ts" id=3144 data-target="#details-3144" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">description</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-3144">
<div class="comment"><p>A description for the environment variable collection, this will be used to describe the
changes in the UI.</p>
</div>
</div>

<a name="GlobalEnvironmentVariableCollection.persistent"></a><span class="ts" id=3143 data-target="#details-3143" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">persistent</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3143">
<div class="comment"><p>Whether the collection should be cached for the workspace and applied to the terminal
across window reloads. When true the collection will be active immediately such when the
window reloads. Additionally, this API will return the cached version if it exists. The
collection will be invalidated when the extension is uninstalled or when the collection
is cleared. Defaults to true.</p>
</div>
</div>

#### Methods
