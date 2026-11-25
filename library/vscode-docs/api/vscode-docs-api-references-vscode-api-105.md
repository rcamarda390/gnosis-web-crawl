---
title: "VS Code API: workspace (cont. 14)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 14)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-104.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-106.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 14).

## workspace (cont. 14)

<a name="workspace.onWillSaveNotebookDocument"></a><span class="ts" id=3526 data-target="#details-3526" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onWillSaveNotebookDocument</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#NotebookDocumentWillSaveEvent">NotebookDocumentWillSaveEvent</a>&gt;</span>
<div class="details collapse" id="details-3526">
<div class="comment"><p>An event that is emitted when a <a href="#NotebookDocument">notebook document</a> will be saved to disk.</p>
<p><em>Note 1:</em> Subscribers can delay saving by registering asynchronous work. For the sake of data integrity the editor
might save without firing this event. For instance when shutting down with dirty files.</p>
<p><em>Note 2:</em> Subscribers are called sequentially and they can <a href="#NotebookDocumentWillSaveEvent.waitUntil">delay</a> saving
by registering asynchronous work. Protection against misbehaving listeners is implemented as such:</p>
<ul>
<li>there is an overall time budget that all listeners share and if that is exhausted no further listener is called</li>
<li>listeners that take a long time or produce errors frequently will not be called anymore</li>
</ul>
<p>The current thresholds are 1.5 seconds as overall time budget and a listener can misbehave 3 times before being ignored.</p>
</div>
</div>

## workspace (cont. 15)

<a name="workspace.onWillSaveTextDocument"></a><span class="ts" id=3522 data-target="#details-3522" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">onWillSaveTextDocument</span><span>: </span><a class="type-ref" href="#Event&amp;lt;T&amp;gt;">Event</a>&lt;<a class="type-ref" href="#TextDocumentWillSaveEvent">TextDocumentWillSaveEvent</a>&gt;</span>
<div class="details collapse" id="details-3522">
<div class="comment"><p>An event that is emitted when a <a href="#TextDocument">text document</a> will be saved to disk.</p>
<p><em>Note 1:</em> Subscribers can delay saving by registering asynchronous work. For the sake of data integrity the editor
might save without firing this event. For instance when shutting down with dirty files.</p>
<p><em>Note 2:</em> Subscribers are called sequentially and they can <a href="#TextDocumentWillSaveEvent.waitUntil">delay</a> saving
by registering asynchronous work. Protection against misbehaving listeners is implemented as such:</p>
<ul>
<li>there is an overall time budget that all listeners share and if that is exhausted no further listener is called</li>
<li>listeners that take a long time or produce errors frequently will not be called anymore</li>
</ul>
<p>The current thresholds are 1.5 seconds as overall time budget and a listener can misbehave 3 times before being ignored.</p>
</div>
</div>

#### Functions
