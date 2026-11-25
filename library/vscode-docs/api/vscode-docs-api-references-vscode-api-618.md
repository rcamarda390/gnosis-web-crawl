---
title: "VS Code API: <a name=\"TestRunProfile\"></a><span class=\"code-item\" id=4484>TestRunProfile</span> (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"TestRunProfile\"></a><span class=\"code-item\" id=4484>TestRunProfile</span> (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-617.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-619.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="TestRunProfile"></a><span class="code-item" id=4484>TestRunProfile</span> (cont. 1).

## <a name="TestRunProfile"></a><span class="code-item" id=4484>TestRunProfile</span> (cont. 1)

<a name="TestRunProfile.isDefault"></a><span class="ts" id=4487 data-target="#details-4487" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">isDefault</span><span>: </span><span class="type-intrinsic">boolean</span></span>
<div class="details collapse" id="details-4487">
<div class="comment"><p>Controls whether this profile is the default action that will
be taken when its kind is actioned. For example, if the user clicks
the generic &quot;run all&quot; button, then the default profile for
<a href="#TestRunProfileKind.Run">TestRunProfileKind.Run</a> will be executed, although the
user can configure this.</p>
<p>Changes the user makes in their default profiles will be reflected
in this property after a <a href="#TestRunProfile.onDidChangeDefault">onDidChangeDefault</a> event.</p>
</div>
</div>

<a name="TestRunProfile.kind"></a><span class="ts" id=4486 data-target="#details-4486" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">kind</span><span>: </span><a class="type-ref" href="#TestRunProfileKind">TestRunProfileKind</a></span>
<div class="details collapse" id="details-4486">
<div class="comment"><p>Configures what kind of execution this profile controls. If there
are no profiles for a kind, it will not be available in the UI.</p>
</div>
</div>

## <a name="TestRunProfile"></a><span class="code-item" id=4484>TestRunProfile</span> (cont. 2)

<a name="TestRunProfile.label"></a><span class="ts" id=4485 data-target="#details-4485" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4485">
<div class="comment"><p>Label shown to the user in the UI.</p>
<p>Note that the label has some significance if the user requests that
tests be re-run in a certain way. For example, if tests were run
normally and the user requests to re-run them in debug mode, the editor
will attempt use a configuration with the same label of the <code>Debug</code>
kind. If there is no such configuration, the default will be used.</p>
</div>
</div>
