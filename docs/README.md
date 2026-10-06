docs
Project history and rules carried over from the Claude project "Gnosis / Web Markdowns".
```
objective.md                  original task brief. Folder layout and file sections there are superseded by the by-subject layout in SKILL.md.
gnosis-import-rules.md        gnosis-mcp sizing, frontmatter, linking, skip rules. Still in force.
vault-authoring-rules.md      producer-side rules from a gnosis-mcp 0.17.5 review. Chunk size, blockquote, link and index rules, test steps. Applied to scripts on 2026-10-06 except: link rewriting, TOC and boilerplate stripping, index file size, post-build golden-query test.
formatting-rules.md           code-block and no-bold rules. Enforced: plain() in sync.py at build, validate.py errors on bold.
history/                      conversion logs from earlier chat-based batches. Historical, not current.
history/crawl-manifest-legacy.md      old URL log. Holds the GitLab 18.11.11-ee crawl record. Not read by sync.py.
history/legacy-scripts/       old build.py and validate.py. Replaced by scripts/sync.py and scripts/validate.py.
history/*-legacy.md           contain /tmp paths and Firecrawl steps that no longer apply.
```
Not carried over: CONVERSION_RULES.yml (replaced by sources.json, hardcodes a local vault path), the earlier vault zips (never saved to the project).
