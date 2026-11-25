---
title: "VS Code API: env (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: env (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-17.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-19.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: env (cont. 1).

## env (cont. 1)

<a name="env.clipboard"></a><span class="ts" id=2598 data-target="#details-2598" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">clipboard</span><span>: </span><a class="type-ref" href="#Clipboard">Clipboard</a></span>
<div class="details collapse" id="details-2598">
<div class="comment"><p>The system clipboard.</p>
</div>
</div>

<a name="env.isAppPortable"></a><span class="ts" id=2602 data-target="#details-2602" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isAppPortable</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2602">
<div class="comment"><p>Indicates whether the application is running in portable mode.</p>
<p>Portable mode is enabled when the application is run from a folder that contains
a <code>data</code> directory, allowing for self-contained installations.</p>
<p>Learn more about <a href="https://code.visualstudio.com/docs/editor/portable">Portable Mode</a>.</p>
</div>
</div>

<a name="env.isNewAppInstall"></a><span class="ts" id=2601 data-target="#details-2601" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isNewAppInstall</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2601">
<div class="comment"><p>Indicates that this is a fresh install of the application.
<code>true</code> if within the first day of installation otherwise <code>false</code>.</p>
</div>
</div>

## env (cont. 2)

<a name="env.isTelemetryEnabled"></a><span class="ts" id=2603 data-target="#details-2603" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isTelemetryEnabled</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-2603">
<div class="comment"><p>Indicates whether the users has telemetry enabled.
Can be observed to determine if the extension should send telemetry.</p>
</div>
</div>

<a name="env.language"></a><span class="ts" id=2597 data-target="#details-2597" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">language</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2597">
<div class="comment"><p>Represents the preferred user-language, like <code>de-CH</code>, <code>fr</code>, or <code>en-US</code>.</p>
</div>
</div>

<a name="env.logLevel"></a><span class="ts" id=2609 data-target="#details-2609" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">logLevel</span><span>: </span><a class="type-ref" href="#LogLevel">LogLevel</a></span>
<div class="details collapse" id="details-2609">
<div class="comment"><p>The current log level of the editor.</p>
</div>
</div>

<a name="env.machineId"></a><span class="ts" id=2599 data-target="#details-2599" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">machineId</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-2599">
<div class="comment"><p>A unique identifier for the computer.</p>
</div>
</div>
