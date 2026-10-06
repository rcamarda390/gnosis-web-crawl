---
title: "Skills Repository: Switch the served version"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/skills-repository.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Skills Repository: Switch the served version."
relates_to: ["bifrost-features-skills-repository", "bifrost-features-skills-repository-4", "bifrost-features-skills-repository-6"]
---

# Skills Repository

> Source: https://docs.getbifrost.ai/features/skills-repository.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Skills Repository: Switch the served version.

## Switch the served version

Every saved version appears in the skill's version history. Click **Versions** in the skill detail header to open the versions popover. You can search versions by version string using the search bar at the top of the popover.

<Frame>
  <img src="https://mintcdn.com/bifrost/p9-XmQ1iM0_3mHtn/media/skills-repository/version-history-table.png?fit=max&auto=format&n=p9-XmQ1iM0_3mHtn&q=85&s=861a50de52ff719a6f4f2e0ee67d92ad" alt="Version history table for a skill" width="662" height="774" data-path="media/skills-repository/version-history-table.png" />
</Frame>

Pick the version you want to inspect. The version details dialog opens as a near-full-screen overlay showing the full skill header with metadata pills, the two-pane file browser with preview, and the action to serve that version.

<Frame>
  <img src="https://mintcdn.com/bifrost/p9-XmQ1iM0_3mHtn/media/skills-repository/version-history-shift-dialog.png?fit=max&auto=format&n=p9-XmQ1iM0_3mHtn&q=85&s=ed693b1a3cd50ceae745897e74cf3052" alt="Version details dialog with Shift to this version action" width="1280" height="945" data-path="media/skills-repository/version-history-shift-dialog.png" />
</Frame>

Shifting changes which version is served to marketplaces and downloads. It does not delete newer versions.

<Note>
  Version validation still compares against the highest created SemVer, not the version you shifted to. For example, if `3.0.0` exists and you shift back to `1.0.0`, the next version still needs to be greater than or compatible with `3.0.0`, such as `3.0.1`, `3.1.0`, or `4.0.0`.
</Note>

## Register Bifrost as a marketplace

Once your repository has skills, click **Register as Marketplace** in the Skills Repository header. The menu provides a Git repository URL for Claude Desktop and Cowork, plus CLI commands for Claude Code and Codex.

<Frame>
  <img src="https://mintcdn.com/bifrost/N_f4tNmUrEDr6I5O/media/skills-repository/claude-desktop-marketplace-url.png?fit=max&auto=format&n=N_f4tNmUrEDr6I5O&q=85&s=f5cc7a101836c6595965b5f3faa7c7f1" alt="Bifrost Register as Marketplace menu showing the Claude Desktop and Cowork Git URL" width="934" height="524" data-path="media/skills-repository/claude-desktop-marketplace-url.png" />
</Frame>

## Claude Desktop and Cowork

1. In Bifrost, open **Skills Repository** and click **Register as Marketplace**.

2. Select **Claude Desktop / Cowork** to copy the marketplace Git URL:

   ```text theme={null}
   <your-bifrost-url>/api/skills/serve/claude-code.git
   ```

3. In Claude Desktop, open **Customize**, then select the **Plugins** tab.

4. Click **Add** and select **Add marketplace**.

<Frame>
  <img src="https://mintcdn.com/bifrost/N_f4tNmUrEDr6I5O/media/skills-repository/claude-desktop-add-marketplace-menu.png?fit=max&auto=format&n=N_f4tNmUrEDr6I5O&q=85&s=326784ad02185fb230d3487921fd71b1" alt="Claude Desktop Plugins page with the Add marketplace option open" width="1816" height="794" data-path="media/skills-repository/claude-desktop-add-marketplace-menu.png" />
</Frame>

5. Paste the Bifrost marketplace URL into the **URL** field, then click **Sync**.

<Frame>
  <img src="https://mintcdn.com/bifrost/N_f4tNmUrEDr6I5O/media/skills-repository/claude-desktop-marketplace-url-dialog.png?fit=max&auto=format&n=N_f4tNmUrEDr6I5O&q=85&s=0c0b957a39ab10aa92b66fec8f319eba" alt="Claude Desktop Add marketplace dialog containing the Bifrost Git repository URL" width="1520" height="766" data-path="media/skills-repository/claude-desktop-marketplace-url-dialog.png" />
</Frame>

6. Open the `bifrost-skills` marketplace and install the skill you want. Bifrost publishes each skill as `bifrost-{skill-name}` and also provides `bifrost-all-skills`.

<Frame>
  <img src="https://mintcdn.com/bifrost/N_f4tNmUrEDr6I5O/media/skills-repository/claude-desktop-bifrost-marketplace.png?fit=max&auto=format&n=N_f4tNmUrEDr6I5O&q=85&s=4b5459fa42d319159f194fa07d98c29b" alt="Claude Desktop showing Bifrost plugins available to install" width="1844" height="718" data-path="media/skills-repository/claude-desktop-bifrost-marketplace.png" />
</Frame>

7. Enable the installed plugin.
