---
title: "Skills Repository: Storage and versioning"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/skills-repository.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Skills Repository: Storage and versioning."
relates_to: ["bifrost-features-skills-repository", "bifrost-features-skills-repository-3", "bifrost-features-skills-repository-5"]
---

# Skills Repository

> Source: https://docs.getbifrost.ai/features/skills-repository.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Skills Repository: Storage and versioning.

## Storage and versioning

When you create a new version, Bifrost copies only the lightweight metadata: the `SKILL.md` content, description, frontmatter fields, and the file paths. The uploaded file objects themselves are not duplicated. Every version that references the same file points to the same underlying stored object, unless you change the contents of the file.

This means you can publish many versions of a skill with large attached files and your storage will not grow with each version. Storage only increases when you upload genuinely new files or modify the content of a file. Renaming or moving existing files across versions costs nothing extra.

When you delete a skill, all of its uploaded file objects are cleaned up alongside it.

## Deleting a folder

Click the **Delete** option in a folder's context menu to delete it. If the folder contains files, Bifrost asks for confirmation before removing everything inside it.

The deletion is applied to the skill only after you save a new version.

## Publish a version

When the skill is ready, click **Create Skill**. A version dialog appears where you choose the version number. Bifrost creates the first immutable version and serves it immediately.

<Frame>
  <img src="https://mintcdn.com/bifrost/p9-XmQ1iM0_3mHtn/media/skills-repository/publish-first-version.png?fit=max&auto=format&n=p9-XmQ1iM0_3mHtn&q=85&s=ba459ed1579d9ceb5018e4ca062196d4" alt="Publishing the first skill version" width="1280" height="681" data-path="media/skills-repository/publish-first-version.png" />
</Frame>

### SemVer expectations

Skill versions use SemVer:

```text theme={null}
MAJOR.MINOR.PATCH[-SUFFIX]
```

Use bumps consistently so marketplaces and harnesses can update predictably:

| Bump | Use for |
| - | - |
| **Patch** | Small fixes that should be safe for existing users, such as typo fixes or clearer instructions. |
| **Minor** | New behavior, new files, or meaningful improvements that remain backward-compatible. |
| **Major** | Breaking changes, removed workflows, renamed required files, or behavior that could surprise existing users. |
| **Suffix** | Pre-release or iteration labels, such as `1.2.0-beta.1`. A different suffix is still a new version. |

<Warning>
  Numeric versions cannot go backwards. If `3.0.0` exists, you cannot publish `1.0.1` or `2.5.0` later, even if you are currently serving an older version.
</Warning>

## Adding new versions

Open a skill and click on **Add New Version**.

<Frame>
  <img src="https://mintcdn.com/bifrost/p9-XmQ1iM0_3mHtn/media/skills-repository/edit-skill-entry.png?fit=max&auto=format&n=p9-XmQ1iM0_3mHtn&q=85&s=646001fd3a5cd04c4f71bd4ae1aeae01" alt="Edit action on a skill detail page" width="1280" height="788" data-path="media/skills-repository/edit-skill-entry.png" />
</Frame>

New versions always create a new snapshot. The existing published versions remain available in version history.

### What changes in adding a new version?

* The **name** is locked. It is the stable identifier used by marketplace plugin names and install URLs.
* The **description, frontmatter, metadata, body, and files** can be updated using the same two-pane workspace as the create flow.
* You choose the new version in a dialog when you click **Save** or **Save & Serve**.

| Action | Result |
| - | - |
| **Save** | Creates a new version, but keeps the currently served version unchanged. |
| **Save & Serve** | Creates a new version and makes it the version users install from the marketplace. |

<Frame>
  <img src="https://mintcdn.com/bifrost/p9-XmQ1iM0_3mHtn/media/skills-repository/edit-skill-save-actions.png?fit=max&auto=format&n=p9-XmQ1iM0_3mHtn&q=85&s=3f3cd3be0842d67a1a18e3a30ecdea14" alt="Save and Save & Serve actions in the skill editor" width="1280" height="787" data-path="media/skills-repository/edit-skill-save-actions.png" />
</Frame>

### Deleting existing files

Removing an existing file means the next saved version will no longer track that file. Older versions still have their own snapshots.

<Warning>
  After you save, restoring a removed uploaded file requires adding or uploading it again.
</Warning>
