---
title: "VS Code API: <a name=\"TerminalProfileProvider\"></a><span class=\"code-item\" id=2018>TerminalProfileProvider</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TerminalProfileProvider\"></a><span class=\"code-item\" id=2018>TerminalProfileProvider</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-580.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-582.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TerminalProfileProvider"></a><span class="code-item" id=2018>TerminalProfileProvider</span>.

## <a name="TerminalProfileProvider"></a><span class="code-item" id=2018>TerminalProfileProvider</span>

<div class="comment"><p>Provides a terminal profile for the contributed terminal profile when launched via the UI or
command.</p>
</div>

#### Methods

<a name="TerminalProfileProvider.provideTerminalProfile"></a><span class="ts" id=2020 data-target="#details-2020" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">provideTerminalProfile</span><span>(</span><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a><span>)</span><span>: </span><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TerminalProfile">TerminalProfile</a>&gt;</span>
<div class="details collapse" id="details-2020">
<div class="comment"><p>Provide the terminal profile.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">token</span><span>: </span><a class="type-ref" href="#CancellationToken">CancellationToken</a></td><td><div class="comment"><p>A cancellation token that indicates the result is no longer needed.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><a class="type-ref" href="#ProviderResult&amp;lt;T&amp;gt;">ProviderResult</a>&lt;<a class="type-ref" href="#TerminalProfile">TerminalProfile</a>&gt;</td><td><div class="comment"><p>The terminal profile.</p>
</div></td></tr>
</table>
</div>
</div>

## <a name="TerminalShellExecution"></a><span class="code-item" id=1972>TerminalShellExecution</span>

<div class="comment"><p>A command that was executed in a terminal.</p>
</div>

#### Properties

<a name="TerminalShellExecution.commandLine"></a><span class="ts" id=1973 data-target="#details-1973" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">commandLine</span><span>: </span><a class="type-ref" href="#TerminalShellExecutionCommandLine">TerminalShellExecutionCommandLine</a></span>
<div class="details collapse" id="details-1973">
<div class="comment"><p>The command line that was executed. The <a href="#TerminalShellExecutionCommandLineConfidence">confidence</a>
of this value depends on the specific shell&#39;s shell integration implementation. This
value may become more accurate after <a href="#window.onDidEndTerminalShellExecution">window.onDidEndTerminalShellExecution</a> is
fired.</p>
<p><strong>Example</strong></p>
<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">// Log the details of the command line on start and end</span></span>
<span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">window</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">onDidStartTerminalShellExecution</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">event</span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF"> =></span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> {</span></span>
