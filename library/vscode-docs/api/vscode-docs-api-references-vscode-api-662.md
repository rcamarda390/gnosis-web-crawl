---
title: "VS Code API: <a name=\"TimelineItem\"></a><span class=\"code-item\" id=3345>TimelineItem</span> (cont. 7)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TimelineItem\"></a><span class=\"code-item\" id=3345>TimelineItem</span> (cont. 7)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-661.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-663.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TimelineItem"></a><span class="code-item" id=3345>TimelineItem</span> (cont. 7).

## <a name="TimelineItem"></a><span class="code-item" id=3345>TimelineItem</span> (cont. 7)

<a name="TimelineItem.tooltip"></a><span class="ts" id=3358 data-target="#details-3358" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">tooltip</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#MarkdownString">MarkdownString</a></span>
<div class="details collapse" id="details-3358">
<div class="comment"><p>The tooltip text when you hover over the timeline item.</p>
</div>
</div>

## <a name="TimelineOptions"></a><span class="code-item" id=3369>TimelineOptions</span>

<div class="comment"><p>Options for a timeline request.</p>
</div>

#### Properties

<a name="TimelineOptions.cursor"></a><span class="ts" id=3370 data-target="#details-3370" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cursor</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3370">
<div class="comment"><p>A <a href="#Timeline.cursor">cursor</a> from a previous result, to request the items that come after it.
<code>undefined</code> requests the newest items.</p>
</div>
</div>

<a name="TimelineOptions.limit"></a><span class="ts" id=3371 data-target="#details-3371" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">limit</span><span>?</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-3371">
<div class="comment"><p>The number of items requested. Returning more or fewer items is allowed; return a
<a href="#Timeline.cursor">cursor</a> when there are more. <code>undefined</code> requests all items.</p>
<p>When a timeline changes, the newest items are requested again, with a <code>limit</code> of at least the
number of items already loaded.</p>
</div>
</div>

<a name="TimelineOptions.triggerKind"></a><span class="ts" id=3372 data-target="#details-3372" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">triggerKind</span><span>: </span><a class="type-ref" href="#TimelineTriggerKind">TimelineTriggerKind</a></span>
<div class="details collapse" id="details-3372">
<div class="comment"><p>Why the timeline is requested.</p>
</div>
</div>

## <a name="TimelineProvider"></a><span class="code-item" id=3373>TimelineProvider</span>

<div class="comment"><p>Provides the timelines of files and folders.</p>
<p>Commands contributed to the <code>timeline/title</code> menu are run with the <a href="#Uri">Uri</a> of the file or folder whose
timeline is shown, or <code>undefined</code> for the workspace timeline. Use the <code>timelineForWorkspace</code> context key in
their <code>when</code> clauses to tell whether the workspace timeline is shown.</p>
</div>

#### Events

<a name="TimelineProvider.onDidChangeTimeline"></a><span class="ts" id=3374 data-target="#details-3374" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onDidChangeTimeline</span><span>?</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#Uri">Uri</a> &#124; <a class="type-ref" href="#Uri">Uri</a>[]&gt;</span>
<div class="details collapse" id="details-3374">
<div class="comment"><p>An optional event to signal that timelines from this provider have changed. Fire the <a href="#Uri">uris</a>
of the files or folders whose timelines changed, or <code>undefined</code> to signal that all of them changed.</p>
<p>Items that are already shown are requested again, so changed and removed items are updated.</p>
</div>
</div>

#### Methods
