---
title: "VS Code API: <a name=\"StatusBarAlignment\"></a><span class=\"code-item\" id=1910>StatusBarAlignment</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"StatusBarAlignment\"></a><span class=\"code-item\" id=1910>StatusBarAlignment</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-536.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-538.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="StatusBarAlignment"></a><span class="code-item" id=1910>StatusBarAlignment</span>.

## <a name="StatusBarAlignment"></a><span class="code-item" id=1910>StatusBarAlignment</span>

<div class="comment"><p>Represents the alignment of status bar items.</p>
</div>

#### Enumeration Members

<a name="StatusBarAlignment.Left"></a><span class="ts" id=1911 data-target="#details-1911" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Left</span><span>: </span><span class="type-literal">1</span></span>
<div class="details collapse" id="details-1911">
<div class="comment"><p>Aligned to the left side.</p>
</div>
</div>

<a name="StatusBarAlignment.Right"></a><span class="ts" id=1912 data-target="#details-1912" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">Right</span><span>: </span><span class="type-literal">2</span></span>
<div class="details collapse" id="details-1912">
<div class="comment"><p>Aligned to the right side.</p>
</div>
</div>

## <a name="StatusBarItem"></a><span class="code-item" id=1913>StatusBarItem</span>

<div class="comment"><p>A status bar item is a status bar contribution that can
show text and icons and run a command on click.</p>
</div>

#### Properties

<a name="StatusBarItem.accessibilityInformation"></a><span class="ts" id=1923 data-target="#details-1923" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">accessibilityInformation</span><span>: </span><a class="type-ref" href="#AccessibilityInformation">AccessibilityInformation</a></span>
<div class="details collapse" id="details-1923">
<div class="comment"><p>Accessibility information used when a screen reader interacts with this StatusBar item</p>
</div>
</div>

<a name="StatusBarItem.alignment"></a><span class="ts" id=1915 data-target="#details-1915" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">alignment</span><span>: </span><a class="type-ref" href="#StatusBarAlignment">StatusBarAlignment</a></span>
<div class="details collapse" id="details-1915">
<div class="comment"><p>The alignment of this item.</p>
</div>
</div>

<a name="StatusBarItem.backgroundColor"></a><span class="ts" id=1921 data-target="#details-1921" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">backgroundColor</span><span>: </span><a class="type-ref" href="#ThemeColor">ThemeColor</a></span>
<div class="details collapse" id="details-1921">
<div class="comment"><p>The background color for this entry.</p>
<p><em>Note</em>: only the following colors are supported:</p>
<ul>
<li><code>new ThemeColor(&#39;statusBarItem.errorBackground&#39;)</code></li>
<li><code>new ThemeColor(&#39;statusBarItem.warningBackground&#39;)</code></li>
</ul>
<p>More background colors may be supported in the future.</p>
<p><em>Note</em>: when a background color is set, the statusbar may override
the <code>color</code> choice to ensure the entry is readable in all themes.</p>
</div>
</div>
