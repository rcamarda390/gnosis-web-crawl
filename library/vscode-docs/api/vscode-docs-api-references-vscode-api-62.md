---
title: "VS Code API: lm (cont. 9)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: lm (cont. 9)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-61.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-63.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: lm (cont. 9).

## lm (cont. 9)

<span class="line"><span style="--shiki-dark:#C586C0;--shiki-light:#AF00DB">if</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> (</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">models</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">length</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> > </span><span style="--shiki-dark:#B5CEA8;--shiki-light:#098658">0</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">) {</span></span>
<span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">    const</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> [</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1">first</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">] = </span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">models</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">;</span></span>
<span class="line"><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">    const</span><span style="--shiki-dark:#4FC1FF;--shiki-light:#0070C1"> response</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> = </span><span style="--shiki-dark:#C586C0;--shiki-light:#AF00DB">await</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080"> first</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">sendRequest</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(...)</span></span>
<span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">    // ...</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">} </span><span style="--shiki-dark:#C586C0;--shiki-light:#AF00DB">else</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000"> {</span></span>

## lm (cont. 10)

<span class="line"><span style="--shiki-dark:#6A9955;--shiki-light:#008000">    // NO chat models available</span></span>
<span class="line"><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">}</span></span></code></pre>
<p>A selector can be written to broadly match all models of a given vendor or family, or it can narrowly select one model by ID.
Keep in mind that the available set of models will change over time, but also that prompts may perform differently in
different models.</p>
<p><em>Note</em> that extensions can hold on to the results returned by this function and use them later. However, when the
<a href="#lm.onDidChangeChatModels">onDidChangeChatModels</a>-event is fired the list of chat models might have changed and extensions should re-query.</p>
</div>
<div class="signature callable-signature">
<table class="table table-bordered">
<tr><th>Parameter</th><th>Description</th></tr>
<tr><td><span class="ident">selector</span><span>?</span><span>: </span><a class="type-ref" href="#LanguageModelChatSelector">LanguageModelChatSelector</a></td><td><div class="comment"><p>A chat model selector. When omitted all chat models are returned.</p>
</div></td></tr>
<tr><th>Returns</th><th>Description</th></tr>
<tr><td><span class="type-ref">Thenable</span>&lt;<a class="type-ref" href="#LanguageModelChat">LanguageModelChat</a>[]&gt;</td><td><div class="comment"><p>An array of chat models, can be empty!</p>
</div></td></tr>
</table>
</div>
</div>

## notebooks

<div class="comment"><p>Namespace for notebooks.</p>
<p>The notebooks functionality is composed of three loosely coupled components:</p>
<ol>
<li><a href="#NotebookSerializer">NotebookSerializer</a> enable the editor to open, show, and save notebooks</li>
<li><a href="#NotebookController">NotebookController</a> own the execution of notebooks, e.g they create output from code cells.</li>
<li>NotebookRenderer present notebook output in the editor. They run in a separate context.</li>
</ol>
</div>

#### Functions
