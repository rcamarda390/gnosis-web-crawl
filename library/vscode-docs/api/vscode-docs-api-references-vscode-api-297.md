---
title: "VS Code API: <a name=\"ExtensionTerminalOptions\"></a><span class=\"code-item\" id=3057>ExtensionTerminalOptions</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ExtensionTerminalOptions\"></a><span class=\"code-item\" id=3057>ExtensionTerminalOptions</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-296.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-298.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ExtensionTerminalOptions"></a><span class="code-item" id=3057>ExtensionTerminalOptions</span>.

## <a name="ExtensionTerminalOptions"></a><span class="code-item" id=3057>ExtensionTerminalOptions</span>

<div class="comment"><p>Value-object describing what options a virtual process terminal should use.</p>
</div>

#### Properties

<a name="ExtensionTerminalOptions.color"></a><span class="ts" id=3061 data-target="#details-3061" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">color</span><span>?</span><span>: </span><a class="type-ref" href="#ThemeColor">ThemeColor</a></span>
<div class="details collapse" id="details-3061">
<div class="comment"><p>The icon <a href="#ThemeColor">ThemeColor</a> for the terminal.
The standard <code>terminal.ansi*</code> theme keys are
recommended for the best contrast and consistency across themes.</p>
</div>
</div>

<a name="ExtensionTerminalOptions.iconPath"></a><span class="ts" id=3060 data-target="#details-3060" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">iconPath</span><span>?</span><span>: </span><a class="type-ref" href="#IconPath">IconPath</a></span>
<div class="details collapse" id="details-3060">
<div class="comment"><p>The icon path or <a href="#ThemeIcon">ThemeIcon</a> for the terminal.</p>
</div>
</div>

<a name="ExtensionTerminalOptions.isTransient"></a><span class="ts" id=3063 data-target="#details-3063" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isTransient</span><span>?</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-3063">
<div class="comment"><p>Opt-out of the default terminal persistence on restart and reload.
This will only take effect when <code>terminal.integrated.enablePersistentSessions</code> is enabled.</p>
</div>
</div>

## <a name="ExtensionTerminalOptions"></a><span class="code-item" id=3057>ExtensionTerminalOptions</span> (cont. 1)

<a name="ExtensionTerminalOptions.location"></a><span class="ts" id=3062 data-target="#details-3062" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">location</span><span>?</span><span>: </span><a class="type-ref" href="#TerminalEditorLocationOptions">TerminalEditorLocationOptions</a> &#124; <a class="type-ref" href="#TerminalSplitLocationOptions">TerminalSplitLocationOptions</a> &#124; <a class="type-ref" href="#TerminalLocation">TerminalLocation</a></span>
<div class="details collapse" id="details-3062">
<div class="comment"><p>The <a href="#TerminalLocation">TerminalLocation</a> or <a href="#TerminalEditorLocationOptions">TerminalEditorLocationOptions</a> or <a href="#TerminalSplitLocationOptions">TerminalSplitLocationOptions</a> for the terminal.</p>
</div>
</div>

<a name="ExtensionTerminalOptions.name"></a><span class="ts" id=3058 data-target="#details-3058" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-3058">
<div class="comment"><p>A human-readable string which will be used to represent the terminal in the UI.</p>
</div>
</div>

<a name="ExtensionTerminalOptions.pty"></a><span class="ts" id=3059 data-target="#details-3059" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">pty</span><span>: </span><a class="type-ref" href="#Pseudoterminal">Pseudoterminal</a></span>
<div class="details collapse" id="details-3059">
<div class="comment"><p>An implementation of <a href="#Pseudoterminal">Pseudoterminal</a> that allows an extension to
control a terminal.</p>
</div>
</div>
