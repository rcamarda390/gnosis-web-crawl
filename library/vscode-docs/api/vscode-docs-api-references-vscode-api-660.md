---
title: "VS Code API: <a name=\"TimelineItem\"></a><span class=\"code-item\" id=3345>TimelineItem</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TimelineItem\"></a><span class=\"code-item\" id=3345>TimelineItem</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-659.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-661.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TimelineItem"></a><span class="code-item" id=3345>TimelineItem</span> (cont. 2).

## <a name="TimelineItem"></a><span class="code-item" id=3345>TimelineItem</span> (cont. 2)

<a name="TimelineItem.command"></a><span class="ts" id=3359 data-target="#details-3359" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>?</span><span>: </span><a class="type-ref" href="#Command">Command</a></span>
<div class="details collapse" id="details-3359">
<div class="comment"><p>The <a href="#Command">Command</a> that should be executed when the timeline item is opened.</p>
<p>For an item that changes multiple resources, such as a commit in a folder or workspace timeline,
use the <code>vscode.changes</code> command to show all of its changes.</p>
</div>
</div>

## <a name="TimelineItem"></a><span class="code-item" id=3345>TimelineItem</span> (cont. 3)

<a name="TimelineItem.contextValue"></a><span class="ts" id=3361 data-target="#details-3361" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">contextValue</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3361">
<div class="comment"><p>Context value of the timeline item. This can be used to contribute specific actions to the item.
For example, a timeline item is given a context value as <code>commit</code>. When contributing actions to <code>timeline/item/context</code>
using <code>menus</code> extension point, you can specify context value for key <code>timelineItem</code> in <code>when</code> expression like <code>timelineItem == commit</code>.</p>
<pre class="shiki" data-lang="text" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span>    "contributes": {</span></span>
<span class="line"><span>        "menus": {</span></span>
<span class="line"><span>            "timeline/item/context": [</span></span>
<span class="line"><span>                {</span></span>
<span class="line"><span>                    "command": "extension.copyCommitId",</span></span>
<span class="line"><span>                    "when": "timelineItem == commit &#x26;&#x26; !listMultiSelection"</span></span>
<span class="line"><span>                }</span></span>
<span class="line"><span>            ]</span></span>
<span class="line"><span>        }</span></span>
<span class="line"><span>    }</span></span></code></pre>
<p>This will show the <code>extension.copyCommitId</code> action only for items where <code>contextValue</code> is <code>commit</code>,
and only when a single item is selected.</p>
<p>Commands contributed to <code>timeline/item/context</code> are run with the following arguments:</p>
<ol>

## <a name="TimelineItem"></a><span class="code-item" id=3345>TimelineItem</span> (cont. 4)

<li>The <a href="#TimelineItem">TimelineItem</a> the command was run on.</li>
<li>The <a href="#Uri">Uri</a> of the file or folder whose timeline is shown, or <code>undefined</code> for the workspace timeline.</li>
<li>The id that the provider of the item was registered with, see <a href="#workspace.registerTimelineProvider">workspace.registerTimelineProvider</a>.</li>
<li>If the item is part of a multi-selection, all selected items from the same provider, including the
first argument. Otherwise <code>undefined</code>.</li>
</ol>
<p>Commands contributed by other extensions receive read-only copies of the items, with all properties
except <a href="#TimelineItem.command">command</a>. The extension that provided the items receives the
original objects.</p>
</div>
</div>

<a name="TimelineItem.description"></a><span class="ts" id=3357 data-target="#details-3357" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">description</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3357">
<div class="comment"><p>A human-readable string describing less prominent details of the timeline item.</p>
</div>
</div>
