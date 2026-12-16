---
title: "Fully local: Machines without internet access"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/recipes/fully-local.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Fully local: Machines without internet access."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-fully-local.md
---

# Fully local

> Source: https://www.agent-memory.dev/docs/recipes/fully-local.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Fully local: Machines without internet access.

## Machines without internet access

"Fully local" means that no session content leaves the machine. It does not mean that setup works offline. agentmemory downloads three things the first time it needs them:
| Download | When | Where it is kept |
| - | - | - |
| The pinned iii engine | First start | ~/.agentmemory/bin |
| The pinned state and http workers | First start, and after an upgrade that changes their versions | The engine's worker cache |
| The Xenova/all-MiniLM-L6-v2 embedding model | First embedding request with EMBEDDING\_PROVIDER=local | A .cache folder inside the installed @huggingface/transformers package |
After these downloads, starts and embeddings need no network.
agentmemory has no setting for the model cache folder and no setting for a local model path. For a machine that never has network access, the options are:
\* \*\*Engine.\*\* If the engine download fails, the CLI prints manual install steps. Put the pinned engine binary in ~/.agentmemory/bin on the offline machine.
\* \*\*Workers.\*\* Set AGENTMEMORY\_WORKER\_BIN\_DIR to a folder that contains executable state and http files. See [Troubleshooting](by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting.md).
\* \*\*Embedding model.\*\* Install agentmemory globally on a connected machine with the same system and version, save one memory so that the model downloads, and copy the .cache folder of the @huggingface/transformers package to the same place on the offline machine. The project does not test this procedure. Use a global install for it: npx runs from a cache folder that changes with each version.
Keyword search needs none of this. With EMBEDDING\_PROVIDER unset and no LLM provider, only the engine and the two workers are downloaded.

## Tips

\* Short tasks such as summaries work with a 4B to 8B instruct model.
\* Some local models write a long reasoning pass before the answer. If graph extraction returns nothing, set AGENTMEMORY\_LLM\_NOTHINK=1 and raise MAX\_TOKENS, or use a model without reasoning.
\* LLM-written compression of each observation also needs AGENTMEMORY\_AUTO\_COMPRESS=true. It makes one request per captured observation.
See [Configuration](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md) for every provider setting.
