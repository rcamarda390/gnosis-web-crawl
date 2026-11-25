---
title: "VS Code API: <a name=\"ChatFollowup\"></a><span class=\"code-item\" id=4870>ChatFollowup</span>"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: <a name=\"ChatFollowup\"></a><span class=\"code-item\" id=4870>ChatFollowup</span>."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-146.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-148.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: <a name="ChatFollowup"></a><span class="code-item" id=4870>ChatFollowup</span>.

## <a name="ChatFollowup"></a><span class="code-item" id=4870>ChatFollowup</span>

<div class="comment"><p>A followup question suggested by the participant.</p>
</div>

#### Properties

<a name="ChatFollowup.command"></a><span class="ts" id=4874 data-target="#details-4874" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">command</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4874">
<div class="comment"><p>By default, the followup goes to the same participant/command. But this property can be set to invoke a different command.</p>
</div>
</div>

<a name="ChatFollowup.label"></a><span class="ts" id=4872 data-target="#details-4872" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">label</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4872">
<div class="comment"><p>A title to show the user. The prompt will be shown by default, when this is unspecified.</p>
</div>
</div>

<a name="ChatFollowup.participant"></a><span class="ts" id=4873 data-target="#details-4873" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">participant</span><span>?</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4873">
<div class="comment"><p>By default, the followup goes to the same participant/command. But this property can be set to invoke a different participant by ID.
Followups can only invoke a participant that was contributed by the same extension.</p>
</div>
</div>

## <a name="ChatFollowup"></a><span class="code-item" id=4870>ChatFollowup</span> (cont. 1)

<a name="ChatFollowup.prompt"></a><span class="ts" id=4871 data-target="#details-4871" data-toggle="collapse" role="button" tabIndex="0" aria-expanded="false"><span class="ident">prompt</span><span>: </span><span class="type-intrinsic">string</span></span>
<div class="details collapse" id="details-4871">
<div class="comment"><p>The message to send to the chat.</p>
</div>
</div>

## <a name="ChatFollowupProvider"></a><span class="code-item" id=4875>ChatFollowupProvider</span>

<div class="comment"><p>Will be invoked once after each request to get suggested followup questions to show the user. The user can click the followup to send it to the chat.</p>
</div>

#### Methods
