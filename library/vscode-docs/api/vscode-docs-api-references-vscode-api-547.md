---
title: "VS Code API: <a name=\"TabGroup\"></a><span class=\"code-item\" id=4774>TabGroup</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TabGroup\"></a><span class=\"code-item\" id=4774>TabGroup</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-546.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-548.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TabGroup"></a><span class="code-item" id=4774>TabGroup</span>.

## <a name="TabGroup"></a><span class="code-item" id=4774>TabGroup</span>

<div class="comment"><p>Represents a group of tabs. A tab group itself consists of multiple tabs.</p>
</div>

#### Properties

<a name="TabGroup.activeTab"></a><span class="ts" id=4777 data-target="#details-4777" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">activeTab</span><span>: </span><a class="type-ref" href="#Tab">Tab</a></span>
<div class="details collapse" id="details-4777">
<div class="comment"><p>The active <a href="#Tab">tab</a> in the group. This is the tab whose contents are currently
being rendered.</p>
<p><em>Note</em> that there can be one active tab per group but there can only be one <a href="#TabGroups.activeTabGroup">active group</a>.</p>
</div>
</div>

<a name="TabGroup.isActive"></a><span class="ts" id=4775 data-target="#details-4775" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isActive</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4775">
<div class="comment"><p>Whether or not the group is currently active.</p>
<p><em>Note</em> that only one tab group is active at a time, but that multiple tab
groups can have an <a href="#TabGroup.activeTab">active tab</a>.</p>
<p><em>See also</em>
<a href="#Tab.isActive">Tab.isActive</a></p>
</div>
</div>

<a name="TabGroup.tabs"></a><span class="ts" id=4778 data-target="#details-4778" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tabs</span><span>: </span>readonly <a class="type-ref" href="#Tab">Tab</a>[]</span>
<div class="details collapse" id="details-4778">
<div class="comment"><p>The list of tabs contained within the group.
This can be empty if the group has no tabs open.</p>
</div>
</div>

## <a name="TabGroup"></a><span class="code-item" id=4774>TabGroup</span> (cont. 1)

<a name="TabGroup.viewColumn"></a><span class="ts" id=4776 data-target="#details-4776" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">viewColumn</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a></span>
<div class="details collapse" id="details-4776">
<div class="comment"><p>The view column of the group.</p>
</div>
</div>

## <a name="TabGroupChangeEvent"></a><span class="code-item" id=4770>TabGroupChangeEvent</span>

<div class="comment"><p>An event describing changes to tab groups.</p>
</div>

#### Properties

<a name="TabGroupChangeEvent.changed"></a><span class="ts" id=4773 data-target="#details-4773" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">changed</span><span>: </span>readonly <a class="type-ref" href="#TabGroup">TabGroup</a>[]</span>
<div class="details collapse" id="details-4773">
<div class="comment"><p>Tab groups that have changed, e.g have changed
their <a href="#TabGroup.isActive">active</a> state.</p>
</div>
</div>

<a name="TabGroupChangeEvent.closed"></a><span class="ts" id=4772 data-target="#details-4772" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">closed</span><span>: </span>readonly <a class="type-ref" href="#TabGroup">TabGroup</a>[]</span>
<div class="details collapse" id="details-4772">
<div class="comment"><p>Tab groups that have been closed.</p>
</div>
</div>

<a name="TabGroupChangeEvent.opened"></a><span class="ts" id=4771 data-target="#details-4771" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">opened</span><span>: </span>readonly <a class="type-ref" href="#TabGroup">TabGroup</a>[]</span>
<div class="details collapse" id="details-4771">
<div class="comment"><p>Tab groups that have been opened.</p>
</div>
</div>
