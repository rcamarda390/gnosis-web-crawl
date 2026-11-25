---
title: "VS Code API: <a name=\"TabGroups\"></a><span class=\"code-item\" id=4779>TabGroups</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TabGroups\"></a><span class=\"code-item\" id=4779>TabGroups</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-547.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-549.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TabGroups"></a><span class="code-item" id=4779>TabGroups</span>.

## <a name="TabGroups"></a><span class="code-item" id=4779>TabGroups</span>

<div class="comment"><p>Represents the main editor area which consists of multiple groups which contain tabs.</p>
</div>

#### Events

<a name="TabGroups.onDidChangeTabGroups"></a><span class="ts" id=4782 data-target="#details-4782" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeTabGroups</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TabGroupChangeEvent">TabGroupChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-4782">
<div class="comment"><p>An <a href="#Event">event</a> which fires when <a href="#TabGroup">tab groups</a> have changed.</p>
</div>
</div>

<a name="TabGroups.onDidChangeTabs"></a><span class="ts" id=4783 data-target="#details-4783" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeTabs</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TabChangeEvent">TabChangeEvent</a>&gt;</span>
<div class="details collapse" id="details-4783">
<div class="comment"><p>An <a href="#Event">event</a> which fires when <a href="#Tab">tabs</a> have changed.</p>
</div>
</div>

#### Properties

<a name="TabGroups.activeTabGroup"></a><span class="ts" id=4781 data-target="#details-4781" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">activeTabGroup</span><span>: </span><a class="type-ref" href="#TabGroup">TabGroup</a></span>
<div class="details collapse" id="details-4781">
<div class="comment"><p>The currently active group.</p>
</div>
</div>

## <a name="TabGroups"></a><span class="code-item" id=4779>TabGroups</span> (cont. 1)

<a name="TabGroups.all"></a><span class="ts" id=4780 data-target="#details-4780" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">all</span><span>: </span>readonly <a class="type-ref" href="#TabGroup">TabGroup</a>[]</span>
<div class="details collapse" id="details-4780">
<div class="comment"><p>All the groups within the group container.</p>
</div>
</div>

#### Methods

## <a name="TabGroups"></a><span class="code-item" id=4779>TabGroups</span> (cont. 2)

<a name="TabGroups.close"></a><span class="ts" id=4785 data-target="#details-4785" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">close</span><span>(</span><span class="ident">tab</span><span>: </span><a class="type-ref" href="#Tab">Tab</a> &#124; readonly <a class="type-ref" href="#Tab">Tab</a>[], <span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</span>
<div class="details collapse" id="details-4785">
<div class="comment"><p>Closes the tab. This makes the tab object invalid and the tab
should no longer be used for further actions.
Note: In the case of a dirty tab, a confirmation dialog will be shown which may be cancelled. If cancelled the tab is still valid</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">tab</span><span>: </span><a class="type-ref" href="#Tab">Tab</a> &#124; readonly <a class="type-ref" href="#Tab">Tab</a>[]</td><td><div class="comment"><p>The tab to close.</p>
</div></td></tr>
<tr><td><span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>When <code>true</code> focus will remain in its current position. If <code>false</code> it will jump to the next tab.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<span class="type-intrinsic">boolean</span>&gt;</td><td><div class="comment"><p>A promise that resolves to <code>true</code> when all tabs have been closed.</p>
</div></td></tr>
</table>
</div>
</div>
