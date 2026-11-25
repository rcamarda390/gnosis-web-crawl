---
title: "VS Code API: <a name=\"TestMessage\"></a><span class=\"code-item\" id=4648>TestMessage</span> (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestMessage\"></a><span class=\"code-item\" id=4648>TestMessage</span> (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-610.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-612.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestMessage"></a><span class="code-item" id=4648>TestMessage</span> (cont. 2).

## <a name="TestMessage"></a><span class="code-item" id=4648>TestMessage</span> (cont. 2)

<a name="TestMessage.contextValue"></a><span class="ts" id=4661 data-target="#details-4661" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">contextValue</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4661">
<div class="comment"><p>Context value of the test item. This can be used to contribute message-
specific actions to the test peek view. The value set here can be found
in the <code>testMessage</code> property of the following <code>menus</code> contribution points:</p>
<ul>
<li><code>testing/message/context</code> - context menu for the message in the results tree</li>
<li><code>testing/message/content</code> - a prominent button overlaying editor content where
 the message is displayed.</li>
</ul>
<p>For example:</p>
<pre class="shiki" data-lang="json" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">"contributes"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">  "menus"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: {</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">    "testing/message/content"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: [</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">      {</span></span>

## <a name="TestMessage"></a><span class="code-item" id=4648>TestMessage</span> (cont. 3)

<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">        "command"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">"extension.deleteCommentThread"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">,</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#0451A5">        "when"</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">"testMessage == canApplyRichDiff"</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">      }</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">    ]</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">  }</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">}</span></span></code></pre>
<p>The command will be called with an object containing:</p>
<ul>
<li><code>test</code>: the <a href="#TestItem">TestItem</a> the message is associated with, <em>if</em> it
 is still present in the <a href="#TestController.items">TestController.items</a> collection.</li>
<li><code>message</code>: the <a href="#TestMessage">TestMessage</a> instance.</li>
</ul>
</div>
</div>

<a name="TestMessage.expectedOutput"></a><span class="ts" id=4658 data-target="#details-4658" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">expectedOutput</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4658">
<div class="comment"><p>Expected test output. If given with <a href="#TestMessage.actualOutput">actualOutput </a>, a diff view will be shown.</p>
</div>
</div>
