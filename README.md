# gnosis-web-crawl

Replayable doc crawl into a committed markdown library, plus named gnosis-mcp vaults (worklab, homelab, ...) built from recipes. See SKILL.md for commands, agent flows and rules, and docs/spec/gnosis-library-and-vaults.md for the design.

- docs-sync workflow: crawl or refresh sources into library/ (opens a PR).
- build-vault workflow: build one vault from gnosis-vaults/<vault>/recipe.md into gnosis-vault-<vault>-YYYY.MM.DD.N.zip (artifact, 30 days).

First setup: Settings > Actions > General > "Allow GitHub Actions to create and approve pull requests".
