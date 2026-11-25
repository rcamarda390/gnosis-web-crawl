---
title: "VS Code API: <a name=\"StatusBarItem\"></a><span class=\"code-item\" id=1913>StatusBarItem</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"StatusBarItem\"></a><span class=\"code-item\" id=1913>StatusBarItem</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-537.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-539.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="StatusBarItem"></a><span class="code-item" id=1913>StatusBarItem</span> (cont. 1).

## <a name="StatusBarItem"></a><span class="code-item" id=1913>StatusBarItem</span> (cont. 1)

<a name="StatusBarItem.color"></a><span class="ts" id=1920 data-target="#details-1920" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">color</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#ThemeColor">ThemeColor</a></span>
<div class="details collapse" id="details-1920">
<div class="comment"><p>The foreground color for this entry.</p>
</div>
</div>

<a name="StatusBarItem.command"></a><span class="ts" id=1922 data-target="#details-1922" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>: </span><span class="type-intrinsic">string</span> &#124; <a class="type-ref" href="#Command">Command</a></span>
<div class="details collapse" id="details-1922">
<div class="comment"><p><a href="#Command">Command</a> or identifier of a command to run on click.</p>
<p>The command must be <a href="#commands.getCommands">known</a>.</p>
<p>Note that if this is a <a href="#Command">Command</a> object, only the <a href="#Command.command">command</a> and <a href="#Command.arguments">arguments</a>
are used by the editor.</p>
</div>
</div>

<a name="StatusBarItem.id"></a><span class="ts" id=1914 data-target="#details-1914" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">id</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1914">
<div class="comment"><p>The identifier of this item.</p>
<p><em>Note</em>: if no identifier was provided by the <a href="#window.createStatusBarItem">window.createStatusBarItem</a>
method, the identifier will match the <a href="#Extension.id">extension identifier</a>.</p>
</div>
</div>

## <a name="StatusBarItem"></a><span class="code-item" id=1913>StatusBarItem</span> (cont. 2)

<a name="StatusBarItem.name"></a><span class="ts" id=1917 data-target="#details-1917" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">name</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1917">
<div class="comment"><p>The name of the entry, like &#39;Python Language Indicator&#39;, &#39;Git Status&#39; etc.
Try to keep the length of the name short, yet descriptive enough that
users can understand what the status bar item is about.</p>
</div>
</div>

<a name="StatusBarItem.priority"></a><span class="ts" id=1916 data-target="#details-1916" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">priority</span><span>: </span><span class="type-intrinsic">number</span></span>
<div class="details collapse" id="details-1916">
<div class="comment"><p>The priority of this item. Higher value means the item should
be shown more to the left.</p>
</div>
</div>

<a name="StatusBarItem.text"></a><span class="ts" id=1918 data-target="#details-1918" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">text</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-1918">
<div class="comment"><p>The text to show for the entry. You can embed icons in the text by leveraging the syntax:</p>
<p><code>My text $(icon-name) contains icons like $(icon-name) this one.</code></p>
<p>Where the icon-name is taken from the ThemeIcon <a href="https://code.visualstudio.com/api/references/icons-in-labels#icon-listing">icon set</a>, e.g.
<code>light-bulb</code>, <code>thumbsup</code>, <code>zap</code> etc.</p>
</div>
</div>
