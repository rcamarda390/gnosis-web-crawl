---
title: "VS Code API: workspace (cont. 27)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 27)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-110.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-112.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 27).

## workspace (cont. 27)

<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">workspace</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">createFileSystemWatcher</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">new</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080"> vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">RelativePattern</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">Uri</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">file</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(&#x3C;</span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99">path</span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99"> to</span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99"> folder</span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99"> outside</span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99"> workspace</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">>), </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'*.js'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">));</span></span></code></pre>

## workspace (cont. 28)

<p>And use a complex glob pattern to watch recursively:</p>

## workspace (cont. 29)

<pre class="shiki" data-lang="ts" shiki-themes dark-plus light-plus" style="--shiki-dark:#D4D4D4;--shiki-light:#000000;--shiki-dark-bg:#1E1E1E;--shiki-light-bg:#FFFFFF" tabindex="0"><code><span class="line"><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">workspace</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">createFileSystemWatcher</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#569CD6;--shiki-light:#0000FF">new</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080"> vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">RelativePattern</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">vscode</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#9CDCFE;--shiki-light:#001080">Uri</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">.</span><span style="--shiki-dark:#DCDCAA;--shiki-light:#795E26">file</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">(&#x3C;</span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99">path</span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99"> to</span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99"> folder</span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99"> outside</span><span style="--shiki-dark:#4EC9B0;--shiki-light:#267F99"> workspace</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">>), </span><span style="--shiki-dark:#CE9178;--shiki-light:#A31515">'**/*.js'</span><span style="--shiki-dark:#D4D4D4;--shiki-light:#000000">));</span></span></code></pre>
