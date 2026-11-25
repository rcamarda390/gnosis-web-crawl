---
title: "Changelog: Fixed (cont. 27)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 27)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-34.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-36.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 27).

## Fixed (cont. 27)

- Shared and MCP-redacted payloads no longer carry pull request urls or owner/repo labels. current.pullRequests survived both passes verbatim: each row's full GitHub url and its owner/repo#123 label named the repository to a paired peer device and to a name-redacted MCP client, the same class of leak #1337 closed for branch names. Sharing now drops the block outright, the way it already drops the project, session and per-branch rows. The MCP pass with include_project_names: false pseudonymizes url and label from the url, the aggregation key, with the same salted hash as the project and branch pseudonyms, domain-separated so rows referring to the same PR still line up while the cost, calls and totals stay untouched; include_project_names: true still sees the real urls and labels. Fixes #1346. (#1431)

## Fixed (cont. 28)

- Shared and MCP-redacted payloads no longer carry git branch names or the working directory of a session. Two identities were riding along in current: the topSessions rows added in #1316 carry projectKey, a dash-encoded absolute path such as -Users-<user>-Projects-<repo>, which redactProjectNames left verbatim even when an MCP client asked not to see project names, and the per-branch rows added in #788 carry the raw branch, which both sanitizeForSharing and the MCP pass let through, so a branch such as exp/extraction-arms reached a shared payload as typed. The MCP pass now hashes projectKey with the same salted pseudonym it already applies to topProjects[].id, hashes the drill-through sessionId on both topSessions and topProjects[].sessionDetails (a Codex id embeds the rollout timestamp the pass blanks out of date), and gives each distinct branch a stable branch-xxxxxx pseudonym, keeping the cost, calls and session counts untouched; a null branch stays null, because unbranched spend is not a name. Sharing drops the per-branch block outright, the way it already drops the project and session rows, since a pseudonymized branch tells a peer device nothing anyway. Nothing changes for the local menubar, the desktop app or the web dashboard, which read the unsanitized payload, and nothing changes for an MCP caller that passes include_project_names: true: it still gets every name as recorded. Closes #1325, #1321. (#1337) Thanks @ozymandiashh.

## Fixed (cont. 29)

- A pull request row now opens the sessions that produced it. Every other aggregate in the app drills through (a day bar, a model name, a task category, a project), but the Pull requests section only ever expanded and collapsed: the PR selection builder and the drill-through callback were threaded through the section four component levels deep and nothing ever called either, so the one report that names actual shipped work had no way into the sessions behind it. An expanded PR row now carries a View sessions for this pull request → control above its work breakdown, the same affordance a project row in Spend already offers; it selects the PR by its URL, the aggregation key the by-PR report is built on, and lands in Sessions with the chip applied and each session's per-turn contribution reconciled against its full cost. The control is its own click target rather than the row, so clicking it or pressing Enter on it never costs the expansion, and a legacy row with no per-turn detail offers it too. Two smaller items from the same review: the sessions list's return-to-the-first-page reset wrote internal state the app does not read while it owns the pagination depth, so revealing another 120 rows and then changing the sort or removing a chip left you deep inside a list that had just been reordered. The reset now rides the same commit as the change that caused it, and the depth a Back/Forward restore brings back is left alone. And the investigation chips were keyed by the label they display, which truncates a session id to 12 characters and a project to its last path segment: two chips that read alike collided into one React key, warned about it, and risked reconciling or removing the wrong one. They are now keyed by the full provider+id and project+branch identity the selection is deduplicated by. Fixes #1317. (#1350) Thanks @ozymandiashh.
