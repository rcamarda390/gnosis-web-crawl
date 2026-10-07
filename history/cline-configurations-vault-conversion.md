# Cline docs (Configurations section) → gnosis-mcp vault (conversion log)

Source: https://docs.cline.bot, Configurations nav group only (9 pages, per the sidebar screenshot: Tools, Rules, Skills, Plugins, MCP, Hooks, Scheduling, Connectors, .clineignore). Discovered exact URLs via `docs.cline.bot/llms.txt` rather than crawling, since Cline's docs (Mintlify) publish a full sitemap with descriptions.

## Deliveries

- `cline-configurations-vault.zip` (2026-08-28) — first cut, `verified_against: Cline docs (docs.cline.bot), 2026-08-28 snapshot` (no version number).
- `cline-configurations-vault-4.1.16.zip` (2026-08-28) — same content, `verified_against: Cline v4.1.16`, every file tagged `cline-4.1.16`.
- `cline-configurations-vault-4.0.12.zip` (2026-08-28) — same content, `verified_against: Cline v4.0.12`, every file tagged `cline-4.0.12`.

**Important caveat:** docs.cline.bot was scraped once. The 4.0.12 build is the *same body text* as 4.1.16, relabeled — it is not a re-scrape of an archived 4.0.12 doc snapshot (Cline's docs site doesn't appear to version by release, and no archive was fetched). If the two Cline releases actually differ in Rules/Skills/Plugins/MCP/Hooks/Scheduling/Connectors/.clineignore behavior, the 4.0.12 vault will misrepresent it. Treat this as a labeling exercise unless/until someone diffs the two versions' real behavior and the content is corrected accordingly.

## Structure (same for both versions, only frontmatter differs)

```
vault/
  index.md                          # root nav
  by-subject/cline/
    index.md                        # subject nav (Cline currently has only this one category)
    configurations/
      index.md                      # category nav: topic list + common-question routing
      tools.md
      rules-overview.md / rules-writing-effective-rules.md / rules-conditional-rules.md /
        rules-what-counts-as-current-context.md / rules-troubleshooting-conditional-rules.md
      skills-overview.md / skills-creating-a-skill.md / skills-where-skills-live.md /
        skills-example-data-analysis-skill.md
      plugins-overview.md / plugins-plugin-manifest-format.md
      mcp-overview.md / mcp-cli.md
      hooks.md
      scheduling.md
      connectors-overview.md / connectors-slack.md / connectors-discord.md /
        connectors-discord-security.md / connectors-other-platforms.md
      clineignore-overview.md / clineignore-what-to-exclude.md
```

26 files per vault (23 content + 3 index). Source pages were split on H2 (falling back to H3 when a single H2 section ran long, e.g. Rules' Conditional Rules and Skills' Writing Your SKILL.md) to stay in the ~1.2-4.7KB band; small H2 sections were grouped together rather than left as stub files.

## Format

YAML frontmatter (title, category, audience: agent, tags, source_url, last_reviewed, verified_against, task, relates_to) + gnosis-styled body, `[[wikilink]]` cross-references between sibling files of the same source page. `tags` includes a `cline-<version>` entry in the versioned builds; `verified_against` reads `Cline v<version>`.

## Notes / caveats

- Firecrawl's markdown export escaped punctuation inconsistently (single vs doubled backslashes before `#`, `*`, etc. depending on the page); the build script's unescape step handles both.
- The splitter is fence-aware (won't cut inside a \`\`\` code block even if a `## `/`### `-looking line appears inside one — this was a real bug in the first pass, fixed before delivery).
- This is a new subject folder (`by-subject/cline/`), not yet merged into any existing master vault — the earlier Headroom vault lives in a separate delivered zip. `by-subject/cline/index.md` only references the Configurations category for now; the rest of docs.cline.bot (Getting Started, Core Workflows, SDK, Enterprise, API, etc.) is not converted.

## Validation done (all three deliveries)

- No file under 50 chars.
- All frontmatter present and well-formed.
- All `[[wikilinks]]` resolve to an existing file in the vault.
- No unbalanced/split code fences.
- Largest file 4.7KB (rules-what-counts-as-current-context.md, a merged group of several small H2/H3 sections).

## To ingest

```
gnosis-mcp ingest ./vault/
gnosis-mcp serve
```

## Build scripts (not included in the delivered zips)

`build.py <version>` — unescapes, fence-aware H2/H3 chunking, frontmatter (version-stamped), writes `/tmp/vault-<version>/by-subject/cline/configurations/*.md`.
`build_index.py <version>` — generates root/subject/category `index.md` files (version-stamped) from `/tmp/manifest-<version>.json`.
`validate.py <vault-path>` — checks min size, frontmatter presence, fence balance, wikilink resolution, max size.
All worked from `/tmp/cline-raw/*.md` (page markdown fetched via Firecrawl scrape, once) in the session's cloud workspace; that workspace is ephemeral, so re-running means re-fetching the 9 pages (URLs are in `llms.txt`) and re-running `build.py <version>` for each version tag needed.

## Status 2026-10-07

- 4.0.12 build: Needs verification. Relabeled copy of the 4.1.16 scrape, not a real 4.0.12 snapshot. Kept, not deleted. Do not ingest both builds into one DB.
- Current repo pipeline stamps cline as version "unpinned" (docs.cline.bot snapshot). Add a real Cline version with a new sources.json entry or --version when Rob names it.
