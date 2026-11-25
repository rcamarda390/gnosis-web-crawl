---
title: "VS Code API: <a name=\"ProgressLocation\"></a><span class=\"code-item\" id=3179>ProgressLocation</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ProgressLocation\"></a><span class=\"code-item\" id=3179>ProgressLocation</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-462.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-464.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ProgressLocation"></a><span class="code-item" id=3179>ProgressLocation</span>.

## <a name="ProgressLocation"></a><span class="code-item" id=3179>ProgressLocation</span>

<div class="comment"><p>A location in the editor at which progress information can be shown. It depends on the
location how progress is visually represented.</p>
</div>

#### Enumeration Members

<a name="ProgressLocation.SourceControl"></a><span class="ts" id=3180 data-target="#details-3180" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">SourceControl</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-3180">
<div class="comment"><p>Show progress for the source control viewlet, as overlay for the icon and as progress bar
inside the viewlet (when visible). Neither supports cancellation nor discrete progress nor
a label to describe the operation.</p>
</div>
</div>

<a name="ProgressLocation.Window"></a><span class="ts" id=3181 data-target="#details-3181" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Window</span><span>: </span><span class="type-literal">10</span></span>
<div class="details collapse" id="details-3181">
<div class="comment"><p>Show progress in the status bar of the editor. Neither supports cancellation nor discrete progress.
Supports rendering of <a href="#ThemeIcon">theme icons</a> via the <code>$(&lt;name&gt;)</code>-syntax in the progress label.</p>
</div>
</div>

<a name="ProgressLocation.Notification"></a><span class="ts" id=3182 data-target="#details-3182" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Notification</span><span>: </span><span class="type-literal">15</span></span>
<div class="details collapse" id="details-3182">
<div class="comment"><p>Show progress as notification with an optional cancel button. Supports to show infinite and discrete
progress but does not support rendering of icons.</p>
</div>
</div>

## <a name="ProgressOptions"></a><span class="code-item" id=3183>ProgressOptions</span>

<div class="comment"><p>Value-object describing where and how progress should show.</p>
</div>

#### Properties

<a name="ProgressOptions.cancellable"></a><span class="ts" id=3188 data-target="#details-3188" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cancellable</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3188">
<div class="comment"><p>Controls if a cancel button should show to allow the user to
cancel the long running operation.  Note that currently only
<code>ProgressLocation.Notification</code> is supporting to show a cancel
button.</p>
</div>
</div>

<a name="ProgressOptions.location"></a><span class="ts" id=3184 data-target="#details-3184" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">location</span><span>: </span><a class="type-ref" href="#ProgressLocation">ProgressLocation</a> &#124; {viewId: <span class="type-intrinsic">string</span>}</span>
<div class="details collapse" id="details-3184">
<div class="comment"><p>The location at which progress should show.</p>
</div>
</div>

<a name="ProgressOptions.title"></a><span class="ts" id=3187 data-target="#details-3187" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">title</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3187">
<div class="comment"><p>A human-readable string which will be used to describe the
operation.</p>
</div>
</div>
