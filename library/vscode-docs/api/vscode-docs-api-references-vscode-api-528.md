---
title: "VS Code API: <a name=\"SourceBreakpoint\"></a><span class=\"code-item\" id=4194>SourceBreakpoint</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"SourceBreakpoint\"></a><span class=\"code-item\" id=4194>SourceBreakpoint</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-527.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-529.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="SourceBreakpoint"></a><span class="code-item" id=4194>SourceBreakpoint</span> (cont. 2).

## <a name="SourceBreakpoint"></a><span class="code-item" id=4194>SourceBreakpoint</span> (cont. 2)

<tr><td><a class="type-ref" href="#SourceBreakpoint">SourceBreakpoint</a></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

#### Properties

<a name="SourceBreakpoint.condition"></a><span class="ts" id=4205 data-target="#details-4205" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">condition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4205">
<div class="comment"><p>An optional expression for conditional breakpoints.</p>
</div>
</div>

<a name="SourceBreakpoint.enabled"></a><span class="ts" id=4204 data-target="#details-4204" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">enabled</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4204">
<div class="comment"><p>Is breakpoint enabled.</p>
</div>
</div>

<a name="SourceBreakpoint.hitCondition"></a><span class="ts" id=4206 data-target="#details-4206" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">hitCondition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4206">
<div class="comment"><p>An optional expression that controls how many hits of the breakpoint are ignored.</p>
</div>
</div>

<a name="SourceBreakpoint.id"></a><span class="ts" id=4203 data-target="#details-4203" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4203">
<div class="comment"><p>The unique ID of the breakpoint.</p>
</div>
</div>

## <a name="SourceBreakpoint"></a><span class="code-item" id=4194>SourceBreakpoint</span> (cont. 3)

<a name="SourceBreakpoint.location"></a><span class="ts" id=4202 data-target="#details-4202" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">location</span><span>: </span><a class="type-ref" href="#Location">Location</a></span>
<div class="details collapse" id="details-4202">
<div class="comment"><p>The source and line position of this breakpoint.</p>
</div>
</div>

<a name="SourceBreakpoint.logMessage"></a><span class="ts" id=4207 data-target="#details-4207" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">logMessage</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4207">
<div class="comment"><p>An optional message that gets logged when this breakpoint is hit. Embedded expressions within {} are interpolated by the debug adapter.</p>
</div>
</div>
