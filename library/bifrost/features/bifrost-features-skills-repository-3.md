---
title: "Skills Repository: Storage and versioning"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/skills-repository.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Skills Repository: Storage and versioning."
relates_to:
  - by-subject/bifrost/features/bifrost-features-skills-repository.md
  - by-subject/bifrost/features/bifrost-features-skills-repository-2.md
  - by-subject/bifrost/features/bifrost-features-skills-repository-4.md
---

# Skills Repository

> Source: https://docs.getbifrost.ai/features/skills-repository.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Skills Repository: Storage and versioning.

## Storage and versioning

When you create a new version, Bifrost copies only the lightweight metadata: the SKILL.md content, description, frontmatter fields, and the file paths. The uploaded file objects themselves are not duplicated. Every version that references the same file points to the same underlying stored object, unless you change the contents of the file.

This means you can publish many versions of a skill with large attached files and your storage will not grow with each version. Storage only increases when you upload genuinely new files or modify the content of a file. Renaming or moving existing files across versions costs nothing extra.

When you delete a skill, all of its uploaded file objects are cleaned up alongside it.

## Deleting a folder

Click the Delete option in a folder's context menu to delete it. If the folder contains files, Bifrost asks for confirmation before removing everything inside it.

The deletion is applied to the skill only after you save a new version.

## Publish a version

When the skill is ready, click Create Skill. A version dialog appears where you choose the version number. Bifrost creates the first immutable version and serves it immediately.

Publishing the first skill version

### SemVer expectations

Skill versions use SemVer:

```text theme={null}
MAJOR.MINOR.PATCH[-SUFFIX]
```

Use bumps consistently so marketplaces and harnesses can update predictably:

| Bump | Use for |
| - | - |
| Patch | Small fixes that should be safe for existing users, such as typo fixes or clearer instructions. |
| Minor | New behavior, new files, or meaningful improvements that remain backward-compatible. |
| Major | Breaking changes, removed workflows, renamed required files, or behavior that could surprise existing users. |
| Suffix | Pre-release or iteration labels, such as 1.2.0-beta.1. A different suffix is still a new version. |

> [!WARNING]
>
> Numeric versions cannot go backwards. If 3.0.0 exists, you cannot publish 1.0.1 or 2.5.0 later, even if you are currently serving an older version.

## Adding new versions

Open a skill and click on Add New Version.

Edit action on a skill detail page

New versions always create a new snapshot. The existing published versions remain available in version history.

### What changes in adding a new version?

* The name is locked. It is the stable identifier used by marketplace plugin names and install URLs.
* The description, frontmatter, metadata, body, and files can be updated using the same two-pane workspace as the create flow.
* You choose the new version in a dialog when you click Save or Save & Serve.

| Action | Result |
| - | - |
| Save | Creates a new version, but keeps the currently served version unchanged. |
| Save & Serve | Creates a new version and makes it the version users install from the marketplace. |

Save and Save & Serve actions in the skill editor

### Deleting existing files

Removing an existing file means the next saved version will no longer track that file. Older versions still have their own snapshots.

> [!WARNING]
>
> After you save, restoring a removed uploaded file requires adding or uploading it again.

## Switch the served version

Every saved version appears in the skill's version history. Click Versions in the skill detail header to open the versions popover. You can search versions by version string using the search bar at the top of the popover.

Version history table for a skill

Pick the version you want to inspect. The version details dialog opens as a near-full-screen overlay showing the full skill header with metadata pills, the two-pane file browser with preview, and the action to serve that version.

Version details dialog with Shift to this version action

Shifting changes which version is served to marketplaces and downloads. It does not delete newer versions.

> [!NOTE]
>
> Version validation still compares against the highest created SemVer, not the version you shifted to. For example, if 3.0.0 exists and you shift back to 1.0.0, the next version still needs to be greater than or compatible with 3.0.0, such as 3.0.1, 3.1.0, or 4.0.0.
