---
title: "VS Code API: <a name=\"OutputChannel\"></a><span class=\"code-item\" id=1839>OutputChannel</span> (cont. 5)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"OutputChannel\"></a><span class=\"code-item\" id=1839>OutputChannel</span> (cont. 5)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-453.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-455.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="OutputChannel"></a><span class="code-item" id=1839>OutputChannel</span> (cont. 5).

## <a name="OutputChannel"></a><span class="code-item" id=1839>OutputChannel</span> (cont. 5)

<a name="OutputChannel.show"></a><span class="ts" id=1855 data-target="#details-1855" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">show</span><span>(</span><span class="ident">column</span><span>?</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a>, <span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span><span>)</span><span>: </span><span class="type-intrinsic">void</span></span>
<div class="details collapse" id="details-1855">
<div class="comment"><p>Reveal this channel in the UI.</p>
<ul>
<li><em>deprecated</em> - Use the overload with just one parameter (<code>show(preserveFocus?: boolean): void</code>).</li>
</ul>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">column</span><span>?</span><span>: </span><a class="type-ref" href="#ViewColumn">ViewColumn</a></td><td><div class="comment"><p>This argument is <strong>deprecated</strong> and will be ignored.</p>
</div></td></tr>
<tr><td><span class="ident">preserveFocus</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></td><td><div class="comment"><p>When <code>true</code> the channel will not take focus.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-intrinsic">void</span></td><td><div class="comment"></div></td></tr>
</table>
</div>
</div>

## <a name="OverviewRulerLane"></a><span class="code-item" id=212>OverviewRulerLane</span>

<div class="comment"><p>Represents different positions for rendering a decoration in an <a href="#DecorationRenderOptions.overviewRulerLane">overview ruler</a>.
The overview ruler supports three lanes.</p>
</div>

#### Enumeration Members

<a name="OverviewRulerLane.Left"></a><span class="ts" id=213 data-target="#details-213" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Left</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-213">
<div class="comment"><p>The left lane of the overview ruler.</p>
</div>
</div>

<a name="OverviewRulerLane.Center"></a><span class="ts" id=214 data-target="#details-214" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Center</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-214">
<div class="comment"><p>The center lane of the overview ruler.</p>
</div>
</div>

<a name="OverviewRulerLane.Right"></a><span class="ts" id=215 data-target="#details-215" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Right</span><span>: </span><span class="type-literal">4</span></span>
<div class="details collapse" id="details-215">
<div class="comment"><p>The right lane of the overview ruler.</p>
</div>
</div>

<a name="OverviewRulerLane.Full"></a><span class="ts" id=216 data-target="#details-216" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Full</span><span>: </span><span class="type-literal">7</span></span>
<div class="details collapse" id="details-216">
<div class="comment"><p>All lanes of the overview ruler.</p>
</div>
</div>
