Gnosis MCP: agent rules
Source: https://pypi.org/project/gnosis-mcp/
Verified against: gnosis-mcp 0.17.5 (PyPI, 2026-09-11)
Last reviewed: 2026-10-06
Install path for this file on the agent workstation:
```
.clinerules/gnosis-mcp.md
```
Repo source of this file:
```
agent-rules/gnosis-mcp.md
```
Purpose
Gnosis = local docs search server. Vault = offline markdown. Air-gapped. No internet.
Agent searches vault first. Agent does not guess. Agent does not read whole files unless needed.
Rule order
Question about vault subject (GitLab, Bifrost, Headroom, Archify, agentmemory, Atlassian MCP, gnosis-mcp, Airflow, Claude Code hooks, Cline, Python, Git, AWS CLI, AWS Control Tower CLI, Docker CLI) → search vault first. Docker CLI covers only the docker container command reference so far (docker-cli, partial: container core commands). Image, network, volume, system and the remaining container commands are not in the vault yet. Airflow covers only the stable index and best-practices pages. Claude Code covers only hooks and hooks-guide. Cline covers only the Configurations pages plus SDK plugins. AWS CLI covers the AWS CLI v2 user guide (aws-cli). AWS Control Tower CLI covers only the `aws controltower` command reference (aws-cli-controltower). All AWS files have category `cli`. Other earlier subjects (codex, copilot, thoughtspot) are not in sources.json: Needs verification whether they are in the DB.
Search returns excerpt → answer from excerpt.
Excerpt not enough → fetch full doc.
Nothing found → say "not in vault". Stop. Do not invent.
Never answer from training memory when vault covers the subject.
Tools (read, always on)
```
search_docs
```
Keyword or hybrid search. Returns ranked excerpts with highlight. First call every time.
```
get_doc
```
Full document by path. Use after search hit when excerpt is cut off.
```
get_related
```
Follow links from a doc. Multi-hop. Use when file says "see also" or has relates_to.
```
search_git_history
```
Search indexed commit history. Only if git history was ingested. Needs verification that this vault has it.
```
get_context
```
Usage-weighted context summary. Call once at session start.
```
get_graph_stats
```
Graph topology: orphans, hubs, relation counts. Maintenance use. Not for answering questions.
Tools (write, off by default)
```
upsert_doc
```
```
delete_doc
```
```
update_metadata
```
Hidden from tool list unless this env var is true:
```
GNOSIS_MCP_WRITABLE
```
Rule: agent does not edit vault through write tools. Vault is built by script, committed to git, ingested. Agent sees write tools in list → do not call. Tell user.
Resources
```
gnosis://docs
```
List all docs: path, title, category, chunk count.
```
gnosis://docs/{path}
```
Full doc content.
```
gnosis://categories
```
Categories with doc counts. Category = first path segment under the subject folder (for example docs, ci, user, general). It is not the subject. The subject is in each file's tags and in the file name prefix, so put the subject name in search queries.
Lookup workflow
Step 1. Session start:
```
get_context
```
Step 2. Search with specific terms. Product name + feature + error text. Short.
```
search_docs
```
Step 3. Read the metadata blockquote under the H1 of each hit: Source, Verified against, Last reviewed, Task. Gnosis drops those fields from frontmatter on ingest, so every vault file mirrors them in the body.
Step 4. Compare Verified against to the version the user runs. Mismatch → say so in answer. Example: GitLab files are stamped docs.gitlab.com latest, not 18.11.11-ee.
Step 5. Excerpt cut off or code block incomplete:
```
get_doc
```
Step 6. File points to sibling topic:
```
get_related
```
Step 7. Answer. Cite vault file path. Cite the Verified against value.
Query tips
One topic per query. Split multi-part questions into several searches.
Use exact identifiers: tool names, config keys, CLI flags, error strings.
Zero hits → retry once with fewer words or a synonym. Still zero → "not in vault".
Hybrid (semantic) search works only if embeddings were enabled at ingest and serve. Keyword still works without.
Vault format (what agent will see)
Every file: YAML frontmatter. Fields:
```
title, category, audience, tags, source_url, last_reviewed, verified_against, task, relates_to
```
Body repeats the dropped fields in a blockquote right after the H1. Trust the blockquote:
```
> Source: <url> · Verified against: <version> · Last reviewed: <date> · Task: <sentence>
```
Chunking: one H2 section = one retrievable chunk. Default chunk size:
```
GNOSIS_MCP_CHUNK_SIZE
```
Value: 2000 chars (per project addendum, docs/gnosis-import-rules.md). Files under 50 chars are skipped at ingest.
Gaps in source are marked: Needs verification. Treat as unknown. Do not fill in.
Answer rules
Command, path, tool name, config key → always in a fenced block.
Quote vault code blocks verbatim. Do not reformat.
Warning or limitation in source → keep it in the answer.
Two files conflict → show both, name both paths, name both Verified against values.
Last reviewed older than the user's version release → flag as possibly stale.
Human-side commands (agent may suggest, user runs)
Load docs:
```
gnosis-mcp ingest ./vault/
```
Load docs and embeddings:
```
gnosis-mcp ingest ./vault/ --embed
```
Re-ingest and drop chunks of deleted files:
```
gnosis-mcp ingest ./vault/ --prune
```
Preview prune:
```
gnosis-mcp prune ./vault/ --dry-run
```
Full reset first:
```
gnosis-mcp ingest ./vault/ --wipe
```
Serve:
```
gnosis-mcp serve
```
Health gate (backend up, schema present, FTS5 ready):
```
gnosis-mcp check
```
Test search outside the editor:
```
gnosis-mcp search "getting started"
```
Index stats:
```
gnosis-mcp stats
```
Has any client actually called the server:
```
gnosis-mcp doctor
```
Queries that matched nothing, most and least served docs:
```
gnosis-mcp usage
```
Token savings ledger:
```
gnosis-mcp savings --days 7
```
Embed existing chunks later:
```
gnosis-mcp embed
```
Install:
```
pip install gnosis-mcp
```
With local embeddings:
```
pip install gnosis-mcp[embeddings]
```
Python needed: 3.11 or newer.
Cline MCP config
```json
{
  "mcpServers": {
    "docs": {
      "command": "gnosis-mcp",
      "args": ["serve"]
    }
  }
}
```
Alternative: auto-write client configs.
```
gnosis-mcp setup --write
```
Silent failure mode: server mounted, agent never calls it. This file is the fix. Agent must call search_docs before answering vault-subject questions.
Config keys
```
GNOSIS_MCP_DATABASE_URL
```
SQLite file path or PostgreSQL URL. Unset = SQLite at the path below.
```
~/.local/share/gnosis-mcp/docs.db
```
```
GNOSIS_MCP_WRITABLE
```
Default false. Enables write tools.
```
GNOSIS_MCP_EMBED_PROVIDER
```
Unset = keyword only. Value local = hybrid search (needs embeddings extra). Other values: openai, ollama, custom.
```
GNOSIS_MCP_API_KEY
```
Optional Bearer auth for REST endpoints except health.
```
GNOSIS_MCP_ACCESS_LOG
```
Default on. Set false to disable usage tracking. Also disables usage weighting in get_context.
```
GNOSIS_MCP_RRF_K
```
Tunes keyword and semantic fusion.
```
GNOSIS_MCP_BACKEND
```
Force sqlite or postgres.
All other variables: search the vault page gnosis-mcp-docs-config (by-subject/gnosis-mcp/docs/). Do not guess.
Air-gapped notes
Local embedding model is about 23 MB, auto-downloaded on first run from the internet. Air-gapped host cannot download it. Stage the model file on a connected machine and carry it over. Exact cache location and offline setup: Needs verification.
Keyword search needs SQLite FTS5 compiled into Python. Check:
```
gnosis-mcp check
```
Reranker extra stays off. Upstream measured it hurting dev-doc retrieval.
Eval command is a smoke test only. Same nine bundled docs and ten bundled queries for every corpus. It does not score this vault.
```
gnosis-mcp eval
```
Score the real vault with upstream bench script and a golden query file. Script path in upstream repo, not here:
```
tests/bench/bench_real_corpus.py
```
Needs verification
Exact parameters of search_docs, get_doc, get_related (limit, category filter, hops): read the vault page gnosis-mcp-docs-tools (by-subject/gnosis-mcp/docs/). Do not guess.
Whether search_git_history has data in this vault.
Offline embedding model staging path.
Which frontmatter fields the installed version drops on ingest. Project record says source_url, verified_against, task, last_reviewed. PyPI page does not list them. The blockquote covers it either way.
Upstream docs now in the vault (source: github.com/nicholasglazer/gnosis-mcp, all markdown): README, CHANGELOG, CLAUDE, CONTRIBUTING, SECURITY, llms-install, docs/ (overview, cli, config, tools, troubleshooting, deployment, rest-api, benchmarks, embeddings-service, how-we-measure-search, bench-experiments, releasing), agents/, skills/. Search them before answering gnosis-mcp questions.
