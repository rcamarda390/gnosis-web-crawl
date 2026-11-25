---
title: "VS Code API: <a name=\"Breakpoint\"></a><span class=\"code-item\" id=4182>Breakpoint</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Breakpoint\"></a><span class=\"code-item\" id=4182>Breakpoint</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-137.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-139.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Breakpoint"></a><span class="code-item" id=4182>Breakpoint</span> (cont. 2).

## <a name="Breakpoint"></a><span class="code-item" id=4182>Breakpoint</span> (cont. 2)

</div>
</div>

#### Properties

<a name="Breakpoint.condition"></a><span class="ts" id=4191 data-target="#details-4191" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">condition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4191">
<div class="comment"><p>An optional expression for conditional breakpoints.</p>
</div>
</div>

<a name="Breakpoint.enabled"></a><span class="ts" id=4190 data-target="#details-4190" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">enabled</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4190">
<div class="comment"><p>Is breakpoint enabled.</p>
</div>
</div>

<a name="Breakpoint.hitCondition"></a><span class="ts" id=4192 data-target="#details-4192" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">hitCondition</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4192">
<div class="comment"><p>An optional expression that controls how many hits of the breakpoint are ignored.</p>
</div>
</div>

<a name="Breakpoint.id"></a><span class="ts" id=4189 data-target="#details-4189" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4189">
<div class="comment"><p>The unique ID of the breakpoint.</p>
</div>
</div>

## <a name="Breakpoint"></a><span class="code-item" id=4182>Breakpoint</span> (cont. 3)

<a name="Breakpoint.logMessage"></a><span class="ts" id=4193 data-target="#details-4193" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">logMessage</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4193">
<div class="comment"><p>An optional message that gets logged when this breakpoint is hit. Embedded expressions within {} are interpolated by the debug adapter.</p>
</div>
</div>

## <a name="BreakpointsChangeEvent"></a><span class="code-item" id=4178>BreakpointsChangeEvent</span>

<div class="comment"><p>An event describing the changes to the set of <a href="#Breakpoint">breakpoints</a>.</p>
</div>

#### Properties

<a name="BreakpointsChangeEvent.added"></a><span class="ts" id=4179 data-target="#details-4179" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">added</span><span>: </span>readonly <a class="type-ref" href="#Breakpoint">Breakpoint</a>[]</span>
<div class="details collapse" id="details-4179">
<div class="comment"><p>Added breakpoints.</p>
</div>
</div>

<a name="BreakpointsChangeEvent.changed"></a><span class="ts" id=4181 data-target="#details-4181" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">changed</span><span>: </span>readonly <a class="type-ref" href="#Breakpoint">Breakpoint</a>[]</span>
<div class="details collapse" id="details-4181">
<div class="comment"><p>Changed breakpoints.</p>
</div>
</div>

<a name="BreakpointsChangeEvent.removed"></a><span class="ts" id=4180 data-target="#details-4180" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">removed</span><span>: </span>readonly <a class="type-ref" href="#Breakpoint">Breakpoint</a>[]</span>
<div class="details collapse" id="details-4180">
<div class="comment"><p>Removed breakpoints.</p>
</div>
</div>
