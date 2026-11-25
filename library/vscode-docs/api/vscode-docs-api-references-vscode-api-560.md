---
title: "VS Code API: <a name=\"TaskPanelKind\"></a><span class=\"code-item\" id=2130>TaskPanelKind</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TaskPanelKind\"></a><span class=\"code-item\" id=2130>TaskPanelKind</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-559.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-561.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TaskPanelKind"></a><span class="code-item" id=2130>TaskPanelKind</span>.

## <a name="TaskPanelKind"></a><span class="code-item" id=2130>TaskPanelKind</span>

<div class="comment"><p>Controls how the task channel is used between tasks</p>
</div>

#### Enumeration Members

<a name="TaskPanelKind.Shared"></a><span class="ts" id=2131 data-target="#details-2131" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Shared</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-2131">
<div class="comment"><p>Shares a panel with other tasks. This is the default.</p>
</div>
</div>

<a name="TaskPanelKind.Dedicated"></a><span class="ts" id=2132 data-target="#details-2132" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Dedicated</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-2132">
<div class="comment"><p>Uses a dedicated panel for this tasks. The panel is not
shared with other tasks.</p>
</div>
</div>

<a name="TaskPanelKind.New"></a><span class="ts" id=2133 data-target="#details-2133" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">New</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-2133">
<div class="comment"><p>Creates a new panel whenever this task is executed.</p>
</div>
</div>

## <a name="TaskPresentationOptions"></a><span class="code-item" id=2134>TaskPresentationOptions</span>

<div class="comment"><p>Controls how the task is presented in the UI.</p>
</div>

#### Properties

<a name="TaskPresentationOptions.clear"></a><span class="ts" id=2140 data-target="#details-2140" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">clear</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2140">
<div class="comment"><p>Controls whether the terminal is cleared before executing the task.</p>
</div>
</div>

<a name="TaskPresentationOptions.close"></a><span class="ts" id=2141 data-target="#details-2141" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">close</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2141">
<div class="comment"><p>Controls whether the terminal is closed after executing the task.</p>
</div>
</div>

<a name="TaskPresentationOptions.echo"></a><span class="ts" id=2136 data-target="#details-2136" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">echo</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2136">
<div class="comment"><p>Controls whether the command associated with the task is echoed
in the user interface.</p>
</div>
</div>

<a name="TaskPresentationOptions.focus"></a><span class="ts" id=2137 data-target="#details-2137" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">focus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2137">
<div class="comment"><p>Controls whether the panel showing the task output is taking focus.</p>
</div>
</div>
