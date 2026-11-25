---
title: "VS Code API: workspace (cont. 20)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/vscode-api.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use VS Code API: workspace (cont. 20)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-107.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api-109.md
---

# VS Code API

> Source: https://code.visualstudio.com/api/references/vscode-api.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use VS Code API: workspace (cont. 20).

## workspace (cont. 20)

<p>Providing a <code>string</code> as <code>globPattern</code> acts as convenience method for watching file events in
all opened workspace folders. It cannot be used to add more folders for file watching, nor will
it report any file events from folders that are not part of the opened workspace folders.</p>
<p><em>Note</em> that case-sensitivity of the <a href="#workspace.createFileSystemWatcher.globPattern">globPattern</a> parameter will depend on the file system
where the watcher is running: on Windows and macOS the matching will be case-insensitive and
on Linux it will be case-sensitive.</p>
<p>Optionally, flags to ignore certain kinds of events can be provided.</p>
<p>To stop listening to events the watcher must be disposed.</p>
<p><em>Note</em> that file events from deleting a folder may not include events for the contained files.
For example, when a folder is moved to the trash, only one event is reported because technically
this is a rename/move operation and not a delete operation for each files within.
On top of that, performance optimizations are in place to fold multiple events that all belong
to the same parent operation (e.g. delete folder) into one event for that parent. As such, if
you need to know about all deleted files, you have to watch with <code></code> and deal with all file
events yourself.</p>
<p><em>Note</em> that file events from recursive file watchers may be excluded based on user configuration.
The setting <code>files.watcherExclude</code> helps to reduce the overhead of file events from folders
that are known to produce many file changes at once (such as <code>.git</code> folders). As such,
it is highly recommended to watch with simple patterns that do not require recursive watchers
where the exclude settings are ignored and you have full control over the events.</p>
<p><em>Note</em> that symbolic links are not automatically followed for file watching unless the path to
watch itself is a symbolic link.</p>

## workspace (cont. 21)

<p><em>Note</em> that the file paths that are reported for having changed may have a different path casing
compared to the actual casing on disk on case-insensitive platforms (typically macOS and Windows
but not Linux). We allow a user to open a workspace folder with any desired path casing and try
to preserve that. This means:</p>
<ul>
<li>if the path is within any of the workspace folders, the path will match the casing of the
workspace folder up to that portion of the path and match the casing on disk for children</li>
<li>if the path is outside of any of the workspace folders, the casing will match the case of the
path that was provided for watching
In the same way, symbolic links are preserved, i.e. the file event will report the path of the
symbolic link as it was provided for watching and not the target.</li>
</ul>
<h3 id="examples">Examples</h3>
<p>The basic anatomy of a file watcher is as follows:</p>
