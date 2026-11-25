---
title: "VS Code API: <a name=\"TerminalOptions\"></a><span class=\"code-item\" id=3040>TerminalOptions</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalOptions\"></a><span class=\"code-item\" id=3040>TerminalOptions</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-577.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-579.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalOptions"></a><span class="code-item" id=3040>TerminalOptions</span>.

## <a name="TerminalOptions"></a><span class="code-item" id=3040>TerminalOptions</span>

<div class="comment"><p>Value-object describing what options a terminal should use.</p>
</div>

#### Properties

<a name="TerminalOptions.color"></a><span class="ts" id=3053 data-target="#details-3053" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">color</span><span>?</span><span>: </span><a class="type-ref" href="#ThemeColor">ThemeColor</a></span>
<div class="details collapse" id="details-3053">
<div class="comment"><p>The icon <a href="#ThemeColor">ThemeColor</a> for the terminal.
The <code>terminal.ansi*</code> theme keys are
recommended for the best contrast and consistency across themes.</p>
</div>
</div>

<a name="TerminalOptions.cwd"></a><span class="ts" id=3044 data-target="#details-3044" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">cwd</span><span>?</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Uri">Uri</a></span>
<div class="details collapse" id="details-3044">
<div class="comment"><p>A path or Uri for the current working directory to be used for the terminal.</p>
</div>
</div>

<a name="TerminalOptions.env"></a><span class="ts" id=3045 data-target="#details-3045" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">env</span><span>?</span><span>: </span></span>
<div class="details collapse" id="details-3045">
<div class="comment"><p>Object with environment variables that will be added to the editor process.</p>
</div>
</div>

## <a name="TerminalOptions"></a><span class="code-item" id=3040>TerminalOptions</span> (cont. 1)

<a name="TerminalOptions.hideFromUser"></a><span class="ts" id=3050 data-target="#details-3050" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">hideFromUser</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3050">
<div class="comment"><p>When enabled the terminal will run the process as normal but not be surfaced to the user
until <code>Terminal.show</code> is called. The typical usage for this is when you need to run
something that may need interactivity but only want to tell the user about it when
interaction is needed. Note that the terminals will still be exposed to all extensions
as normal. The hidden terminals will not be restored when the workspace is next opened.</p>
</div>
</div>

<a name="TerminalOptions.iconPath"></a><span class="ts" id=3052 data-target="#details-3052" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">iconPath</span><span>?</span><span>: </span><a class="type-ref" href="#IconPath">IconPath</a></span>
<div class="details collapse" id="details-3052">
<div class="comment"><p>The icon path or <a href="#ThemeIcon">ThemeIcon</a> for the terminal.</p>
</div>
</div>

<a name="TerminalOptions.isTransient"></a><span class="ts" id=3055 data-target="#details-3055" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isTransient</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3055">
<div class="comment"><p>Opt-out of the default terminal persistence on restart and reload.
This will only take effect when <code>terminal.integrated.enablePersistentSessions</code> is enabled.</p>
</div>
</div>
