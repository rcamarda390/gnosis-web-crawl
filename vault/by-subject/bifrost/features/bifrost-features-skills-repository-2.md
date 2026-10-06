---
title: "Skills Repository: 2. Write the `SKILL.md` body"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/skills-repository.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Skills Repository: 2. Write the `SKILL.md` body."
relates_to: ["bifrost-features-skills-repository", "bifrost-features-skills-repository-3"]
---

# Skills Repository

> Source: https://docs.getbifrost.ai/features/skills-repository.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Skills Repository: 2. Write the `SKILL.md` body.

## 2. Write the `SKILL.md` body

Click the **SKILL.md** node in the file tree on the left sidebar to open the markdown editor. The editor stores only the Markdown body of `SKILL.md`. Bifrost generates the YAML frontmatter from the fields above, then appends this body underneath it.

The editor has **Edit** and **Preview** tabs so you can switch between writing and previewing the rendered output.

Use this space for the instructions that should load after a harness activates the skill. Keep discovery fields such as name, description, license, compatibility, allowed tools, and metadata in the sidebar panes.

For the canonical guidance on writing effective Agent Skills, use the Agent Skills docs:

* [Agent Skills specification](https://agentskills.io/specification)
* [Skill creator best practices](https://agentskills.io/skill-creation/best-practices)
* [Optimizing skill descriptions](https://agentskills.io/skill-creation/optimizing-descriptions)

<Note>
  If your skill depends on supporting files, upload them in the file manager below and reference them from the body with `@`.
</Note>

<Frame>
  <img src="https://mintcdn.com/bifrost/p9-XmQ1iM0_3mHtn/media/skills-repository/skill-md-editor.png?fit=max&auto=format&n=p9-XmQ1iM0_3mHtn&q=85&s=2f2e80aa55a04e9ec9657f5911e0ee53" alt="SKILL.md markdown editor" width="1280" height="787" data-path="media/skills-repository/skill-md-editor.png" />
</Frame>

## 3. Reference files with `@`

When your skill body needs to point to an uploaded file, type `@` in the markdown editor. A dropdown appears listing matching files and folders from the file tree, showing each item's name alongside its relative path. Select an entry and Bifrost inserts a markdown link for you:

```md theme={null}
Before responding, read @[style-guide.md](./references/style-guide.md) for conventions.
```

You type `@sty`, pick the file from the dropdown, and the editor expands it into the full relative-path link.

<Frame>
  <img src="https://mintcdn.com/bifrost/p9-XmQ1iM0_3mHtn/media/skills-repository/skill-md-at-reference.png?fit=max&auto=format&n=p9-XmQ1iM0_3mHtn&q=85&s=d174c4113cff182aa59dca1bb7732f05" alt="Using @ to reference attached files in the SKILL.md editor" width="1280" height="786" data-path="media/skills-repository/skill-md-at-reference.png" />
</Frame>

## Add files and folders

The **Files** section in the left sidebar below the pane-selector buttons is where you attach scripts, references, templates, and any other supporting content the skill needs.

The file tree starts at **root** with the `SKILL.md` node at the top. A search bar above the tree lets you filter files by path. The context menu on each row gives you three actions:

* **Add file** -- add a single file into that location
* **Add Folder** -- create a new empty subfolder (type the name and confirm with the checkmark)
* **Upload folder** -- upload an entire folder from your machine, preserving its structure

<Frame>
  <img src="https://mintcdn.com/bifrost/p9-XmQ1iM0_3mHtn/media/skills-repository/file-manager-overview.png?fit=max&auto=format&n=p9-XmQ1iM0_3mHtn&q=85&s=8cfc13d8119f5a146fd86ebc1ec1efb8" alt="File tree in the left sidebar with search bar, SKILL.md node, and Add file, Upload folder, and Folder buttons" width="600" height="1186" data-path="media/skills-repository/file-manager-overview.png" />
</Frame>

Every folder in the tree has the same set of actions, so you can add files or create subfolders at any depth directly.
