# Gnosis-MCP Import Rules

Addendum to the Objective. Apply whenever the output target is gnosis-mcp. These override the generic folder and metadata defaults in objective.md.

## Add to clarifying questions

```
6. Will this output be imported into gnosis-mcp?
```

## File sizing

Gnosis chunks every file by H2 heading. One big file becomes many ungrouped chunks with no file-level structure.

```
2-4 KB per file
1 topic per file
1 H2 section = 1 retrievable chunk, keep each H2 self-contained
GNOSIS_MCP_CHUNK_SIZE = 2000 chars (default)
```

If a section runs long, gnosis falls back to splitting on H3/H4. Do not rely on that, split the source yourself. Never let a single code block or table exceed the chunk size, gnosis will not split inside one.

## Frontmatter

Gnosis parses only YAML frontmatter, not the markdown-header block (Source URL / Last Reviewed / Verified Against / Task) from objective.md. Use one block at the top of every file:

```yaml
---
title:
category:
audience: agent
tags: []
source_url:
last_reviewed:
verified_against:
task:
relates_to: []
---
```

title falls back to the first H1. category falls back to the parent folder name, so keep by-subject/ folder names clean.

## Linking

relates_to in frontmatter builds the link graph used by get_related. Plain markdown links and [[wikilinks]] in the body also auto-link as content_link.

Optional typed edges via a relations: block:

```
prerequisite, depends_on, summarizes, summarized_by, extends,
extended_by, replaces, replaced_by, audited_by, audits, implements,
implemented_by, tests, tested_by, example_of, references
```

## Skip rules

Files under 50 chars are skipped. Do not generate stub files.

## Formats accepted beyond .md

```
.txt .ipynb .toml .csv .json
```

## Ingest / serve

```
gnosis-mcp ingest ./docs/
gnosis-mcp serve
```

Cline MCP config:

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
