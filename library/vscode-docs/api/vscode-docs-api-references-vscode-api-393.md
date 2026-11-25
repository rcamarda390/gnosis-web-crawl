---
title: "VS Code API: <a name=\"LocationLink\"></a><span class=\"code-item\" id=1743>LocationLink</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"LocationLink\"></a><span class=\"code-item\" id=1743>LocationLink</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-392.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-394.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="LocationLink"></a><span class="code-item" id=1743>LocationLink</span>.

## <a name="LocationLink"></a><span class="code-item" id=1743>LocationLink</span>

<div class="comment"><p>Represents the connection of two locations. Provides additional metadata over normal <a href="#Location">locations</a>,
including an origin range.</p>
</div>

#### Properties

<a name="LocationLink.originSelectionRange"></a><span class="ts" id=1744 data-target="#details-1744" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">originSelectionRange</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-1744">
<div class="comment"><p>Span of the origin of this link.</p>
<p>Used as the underlined span for mouse definition hover. Defaults to the word range at
the definition position.</p>
</div>
</div>

<a name="LocationLink.targetRange"></a><span class="ts" id=1746 data-target="#details-1746" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">targetRange</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-1746">
<div class="comment"><p>The full target range of this link.</p>
</div>
</div>

<a name="LocationLink.targetSelectionRange"></a><span class="ts" id=1747 data-target="#details-1747" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">targetSelectionRange</span><span>?</span><span>: </span><a class="type-ref" href="#Range">Range</a></span>
<div class="details collapse" id="details-1747">
<div class="comment"><p>The span of this link.</p>
</div>
</div>

<a name="LocationLink.targetUri"></a><span class="ts" id=1745 data-target="#details-1745" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">targetUri</span><span>: </span><a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-1745">
<div class="comment"><p>The target resource identifier of this link.</p>
</div>
</div>

## <a name="LogLevel"></a><span class="code-item" id=2575>LogLevel</span>

<div class="comment"><p>Log levels</p>
</div>

#### Enumeration Members

<a name="LogLevel.Off"></a><span class="ts" id=2576 data-target="#details-2576" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Off</span><span>: </span><span class="type-literal">0</span></span>
<div class="details collapse" id="details-2576">
<div class="comment"><p>No messages are logged with this level.</p>
</div>
</div>

<a name="LogLevel.Trace"></a><span class="ts" id=2577 data-target="#details-2577" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Trace</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-2577">
<div class="comment"><p>All messages are logged with this level.</p>
</div>
</div>

<a name="LogLevel.Debug"></a><span class="ts" id=2578 data-target="#details-2578" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Debug</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-2578">
<div class="comment"><p>Messages with debug and higher log level are logged with this level.</p>
</div>
</div>

<a name="LogLevel.Info"></a><span class="ts" id=2579 data-target="#details-2579" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Info</span><span>: </span><span class="type-literal">3</span></span>
<div class="details collapse" id="details-2579">
<div class="comment"><p>Messages with info and higher log level are logged with this level.</p>
</div>
</div>
