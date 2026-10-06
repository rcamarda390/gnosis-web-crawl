# Headroom docs → gnosis-mcp vault (conversion log)

Source: https://headroom-docs.vercel.app/docs (entire site, 49 pages, no advertising/marketing pages found — all first-party Headroom docs).

Delivered as `headroom-vault.zip` in chat on 2026-08-28.

## Structure

```
vault/
  index.md                          # root navigation, category map, common-question routing
  by-subject/headroom-ai/
    getting-started/
    compression-engine/
    proxy/
    integrations/
    editor-integrations/
    memory/
    operations/
    troubleshooting/
    project-meta/
```

Each category folder has its own `index.md`. 135 content files total, converted from 49 source pages (large pages like `proxy`, `configuration`, `troubleshooting`, `api-reference`, `releases` were split by H2/H3/H4 boundary into multiple 2-6KB topic files; the first split-part always keeps the original page slug as its filename so `[[wikilinks]]` to the source page resolve).

## Format

Each file has YAML frontmatter (title, category, audience: agent, tags, source_url, last_reviewed, verified_against, task, relates_to) followed by gnosis-styled markdown body (H2 = one retrievable chunk, code blocks/tables kept intact, internal cross-references as `[[wikilink]]`).

## Validation done

- No file under 50 chars (gnosis skip-rule).
- No missing/malformed frontmatter.
- All `[[wikilinks]]` resolve to an existing file in the vault.
- Largest file: ~6.4KB (an environment-variable reference table that can't be split further without breaking mid-table).

## To ingest

```
gnosis-mcp ingest ./vault/
gnosis-mcp serve
```

## Build scripts (not included in the delivered zip)

`build.py` — splits raw per-page markdown into gnosis-formatted, frontmattered files.
`build_index.py` — generates the root and per-category `index.md` files.
Both worked from `/tmp/headroom-vault/raw/*.md` (hand-cleaned scrapes of each doc page) in the session's cloud workspace; that workspace is ephemeral, so re-running the conversion means re-scraping the site.
