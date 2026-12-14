---
title: "Skills Repository: 3. Reference files with @"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/skills-repository.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Skills Repository: 3. Reference files with @."
relates_to:
  - by-subject/bifrost/features/bifrost-features-skills-repository.md
  - by-subject/bifrost/features/bifrost-features-skills-repository-3.md
---

# Skills Repository

> Source: https://docs.getbifrost.ai/features/skills-repository.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Skills Repository: 3. Reference files with @.

## 3. Reference files with @

When your skill body needs to point to an uploaded file, type @ in the markdown editor. A dropdown appears listing matching files and folders from the file tree, showing each item's name alongside its relative path. Select an entry and Bifrost inserts a markdown link for you:

```md theme={null}
Before responding, read @[style-guide.md](./references/style-guide.md) for conventions.
```

You type @sty, pick the file from the dropdown, and the editor expands it into the full relative-path link.

Using @ to reference attached files in the SKILL.md editor

## Add files and folders

The Files section in the left sidebar below the pane-selector buttons is where you attach scripts, references, templates, and any other supporting content the skill needs.

The file tree starts at root with the SKILL.md node at the top. A search bar above the tree lets you filter files by path. The context menu on each row gives you three actions:

* Add file -- add a single file into that location
* Add Folder -- create a new empty subfolder (type the name and confirm with the checkmark)
* Upload folder -- upload an entire folder from your machine, preserving its structure

File tree in the left sidebar with search bar, SKILL.md node, and Add file, Upload folder, and Folder buttons

Every folder in the tree has the same set of actions, so you can add files or create subfolders at any depth directly.

## Adding a file

Choosing Add file gives you four source types:

| Source | What it does |
| - | - |
| Upload | Pick a file from your machine to upload directly. |
| From text | Creates a file you can write or paste content into directly. |
| From URL | References an http:// or https:// URL. The content is fetched from that URL when the skill is served, so it stays up to date with the remote source. |
| From data URL | References a data: URL for content you already have base64-encoded or inline. |

Add file dropdown showing Via text, Via URL, Via data URL, and Via upload options

After choosing a source type, an inline text input appears in the file tree for you to type the filename. Confirm with the checkmark. Once confirmed, the right pane opens the appropriate editor for that source type:

* Text: A free-form text area where you type or paste the file content.
* URL: A single text input to paste the URL, with a note that it is stored as a live reference.
* Data URL: A text area to paste the data URL.
* Upload: A file picker to select and upload the file directly.

For text, URL, and data URL files you can edit the content later by selecting the file in the tree. Upload files are stored and referred and cannot be edited in place -- delete and re-upload to replace them.

New text file selected in the file tree with its source editor open in the right pane

## Creating a folder

Click Add folder and an inline text input appears with a folder-name placeholder. Type your folder name and confirm with the checkmark. The new folder appears in the tree immediately, with its own set of Add file, Add folder and Upload folder buttons.

Inline folder name input with placeholder and confirm/cancel buttons

## Uploading a folder

Click Upload folder to bring in an entire directory from your machine. Bifrost preserves the folder structure and creates each file under its original relative path.

## Moving files and folders

In the context menu of any file you will find the move option. Clicking it opens a submenu listing every folder and subfolder in the tree. Pick the destination and the item moves there.

Move submenu listing available destination folders

Moving a file or folder only changes its location in the tree. Stored file references stay intact, so you can reorganize without re-uploading anything.
