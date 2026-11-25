---
title: "VS Code API: <a name=\"Tab\"></a><span class=\"code-item\" id=4758>Tab</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"Tab\"></a><span class=\"code-item\" id=4758>Tab</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-545.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-547.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="Tab"></a><span class="code-item" id=4758>Tab</span> (cont. 1).

## <a name="Tab"></a><span class="code-item" id=4758>Tab</span> (cont. 1)

<a name="Tab.isPinned"></a><span class="ts" id=4764 data-target="#details-4764" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isPinned</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4764">
<div class="comment"><p>Whether or not the tab is pinned (pin icon is present).</p>
</div>
</div>

<a name="Tab.isPreview"></a><span class="ts" id=4765 data-target="#details-4765" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isPreview</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4765">
<div class="comment"><p>Whether or not the tab is in preview mode.</p>
</div>
</div>

<a name="Tab.label"></a><span class="ts" id=4759 data-target="#details-4759" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4759">
<div class="comment"><p>The text displayed on the tab.</p>
</div>
</div>

## <a name="TabChangeEvent"></a><span class="code-item" id=4766>TabChangeEvent</span>

<div class="comment"><p>An event describing change to tabs.</p>
</div>

#### Properties

<a name="TabChangeEvent.changed"></a><span class="ts" id=4769 data-target="#details-4769" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">changed</span><span>: </span>readonly <a class="type-ref" href="#Tab">Tab</a>[]</span>
<div class="details collapse" id="details-4769">
<div class="comment"><p>Tabs that have changed, e.g have changed
their <a href="#Tab.isActive">active</a> state.</p>
</div>
</div>

<a name="TabChangeEvent.closed"></a><span class="ts" id=4768 data-target="#details-4768" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">closed</span><span>: </span>readonly <a class="type-ref" href="#Tab">Tab</a>[]</span>
<div class="details collapse" id="details-4768">
<div class="comment"><p>The tabs that have been closed.</p>
</div>
</div>

<a name="TabChangeEvent.opened"></a><span class="ts" id=4767 data-target="#details-4767" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">opened</span><span>: </span>readonly <a class="type-ref" href="#Tab">Tab</a>[]</span>
<div class="details collapse" id="details-4767">
<div class="comment"><p>The tabs that have been opened.</p>
</div>
</div>
