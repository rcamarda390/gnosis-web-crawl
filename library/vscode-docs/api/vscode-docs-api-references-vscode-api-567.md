---
title: "VS Code API: <a name=\"TelemetrySender\"></a><span class=\"code-item\" id=4815>TelemetrySender</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TelemetrySender\"></a><span class=\"code-item\" id=4815>TelemetrySender</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-566.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-568.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TelemetrySender"></a><span class="code-item" id=4815>TelemetrySender</span>.

## <a name="TelemetrySender"></a><span class="code-item" id=4815>TelemetrySender</span>

<div class="comment"><p>The telemetry sender is the contract between a telemetry logger and some telemetry service. <strong>Note</strong> that extensions must NOT
call the methods of their sender directly as the logger provides extra guards and cleaning.</p>
<pre class="shiki" data-lang="js" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> sender</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">: </span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99">vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99">TelemetrySender</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = {...};</span></span>
<span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> logger</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">env</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">createTelemetryLogger</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">sender</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">);</span></span>
<span class="line"></span>
<span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// GOOD - uses the logger</span></span>

## <a name="TelemetrySender"></a><span class="code-item" id=4815>TelemetrySender</span> (cont. 1)

<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">logger</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">logUsage</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'myEvent'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, { </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">myData:</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515"> 'myValue'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> });</span></span>
<span class="line"></span>
<span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// BAD - uses the sender directly: no data cleansing, ignores user settings, no echoing to the telemetry output channel etc</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">sender</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">logEvent</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'myEvent'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">, { </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">myData:</span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515"> 'myValue'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> });</span></span></code></pre>
</div>

#### Methods
