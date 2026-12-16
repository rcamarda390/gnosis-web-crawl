---
title: "Import documents"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/guides/import-documents.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Import documents."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-import-documents-2.md
---

# Import documents

> Source: https://www.agent-memory.dev/docs/guides/import-documents.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Import documents.

> Load a Markdown, PDF, or Word document into agentmemory by splitting it into chunks and saving each chunk through the REST API.
agentmemory has no document importer. It stores what agents capture and what you save. To load a document, split it into chunks and save each chunk with POST /agentmemory/remember.
Some endpoints look similar but do other jobs:
\* /compress-file rewrites a Markdown file on disk into a shorter version with your LLM provider. It stores no memories.
\* /replay/import-jsonl and agentmemory import-jsonl import agent session transcripts, not documents.
\* POST /agentmemory/import restores a JSON export from GET /agentmemory/export.

## PDF and Word files

Convert the file to Markdown or plain text first, with any converter you trust. Then use the script below. Check the converted text before you import it: hooks and saves redact known secret patterns, but they do not remove all personal or confidential data.

## Import a Markdown file

The script splits the file at headings, then splits long sections at blank lines so each chunk stays under a size limit. It saves each chunk as one memory.
Save it as import-markdown.mjs. It needs Node.js 20 or newer and a running agentmemory server.
```javascript import-markdown.mjs theme={"dark"}
import { readFile } from 'node:fs/promises';
import { homedir } from 'node:os';
import { basename, join, resolve } from 'node:path';
const [file, project] = process.argv.slice(2);
if (!file || !project) {
console.error('Usage: node import-markdown.mjs  ');
process.exit(1);
}
const base = process.env.AGENTMEMORY\_URL || 'http://localhost:3111';
const secret = process.env.AGENTMEMORY\_SECRET
|| (await readFile(join(homedir(), '.agentmemory', 'secret'), 'utf8')).trim();
const MAX\_CHARS = 2000;
function chunk(markdown) {
const sections = markdown.split(/\n(?=#{1,6} )/);
const chunks = [];
for (const section of sections) {
let current = '';
for (const part of section.split(/\n\s\*\n/)) {
if (current && current.length + part.length + 2 > MAX\_CHARS) {
chunks.push(current.trim());
current = '';
}
current += (current ? '\n\n' : '') + part;
}
if (current.trim()) chunks.push(current.trim());
}
return chunks;
}
const path = resolve(file);
const chunks = chunk(await readFile(path, 'utf8'));
const source = basename(path);
for (const [i, text] of chunks.entries()) {
const response = await fetch(`${base}/agentmemory/remember`, {
method: 'POST',
headers: {
Authorization: `Bearer ${secret}`,
'Content-Type': 'application/json',
},
body: JSON.stringify({
content: `${source} (part ${i + 1} of ${chunks.length})\n\n${text}`,
type: 'fact',
concepts: [source],
files: [path],
project,
}),
});
const body = await response.json();
if (response.status !== 201 || !body.success) {
throw new Error(`Chunk ${i + 1} failed: ${response.status} ${JSON.stringify(body)}`);
}
console.log(`Saved part ${i + 1}/${chunks.length} as ${body.memory.id}`);
}
```
Run it:
```bash theme={"dark"}
node import-markdown.mjs docs/architecture.md payments-api
```

## Import a Markdown file (cont. 1)

When AGENTMEMORY\_SECRET is not set in the shell, the script reads the generated secret file. If you set AGENTMEMORY\_SECRET in .env, export the same value in the shell first. On Windows, run the script from PowerShell the same way; the generated file is %USERPROFILE%\.agentmemory\secret.

## Request fields

POST /agentmemory/remember needs a bearer token and Content-Type: application/json. A success returns 201 with success: true and the saved memory.
| Field | Required | Value |
| - | - | - |
| content | Yes | The text to store. Must not be empty |
| type | No | pattern, preference, architecture, bug, workflow, or fact. Other values become fact |
| concepts | No | Array of strings, used as tags |
| files | No | Array of file paths |
| project | No | A non-empty project identifier. Use the same value your agents use; see [Keep project context](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-project-context.md) |
| ttlDays | No | Days until the auto-forget sweep deletes the memory |
| agentId | No | Tags the memory with an agent id |
