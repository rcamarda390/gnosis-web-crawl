# gnosis-web-crawl

Replayable doc crawl into a gnosis-mcp vault. See SKILL.md for commands and rules.

First setup: Settings > Actions > General > "Allow GitHub Actions to create and approve pull requests". Then Actions > docs-sync > Run workflow.

Sources: see sources.json. Types: llms, github_docs, pypi_readme, sphinx_html, local_snapshot.
codeburn is three sources: codeburn (site /docs) and codeburn-site (other site pages) read committed markdown from snapshots/, codeburn-repo reads the getagentseal/codeburn GitHub repo.
