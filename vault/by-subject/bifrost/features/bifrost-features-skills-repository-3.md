---
title: "Skills Repository: Adding a file"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/skills-repository.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Skills Repository: Adding a file."
relates_to: ["bifrost-features-skills-repository", "bifrost-features-skills-repository-2", "bifrost-features-skills-repository-4"]
---

# Skills Repository

> Source: https://docs.getbifrost.ai/features/skills-repository.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Skills Repository: Adding a file.

## Adding a file

Choosing **Add file** gives you four source types:

| Source | What it does |
| - | - |
| **Upload** | Pick a file from your machine to upload directly. |
| **From text** | Creates a file you can write or paste content into directly. |
| **From URL** | References an `http://` or `https://` URL. The content is fetched from that URL when the skill is served, so it stays up to date with the remote source. |
| **From data URL** | References a `data:` URL for content you already have base64-encoded or inline. |

<Frame>
  <img src="https://mintcdn.com/bifrost/p9-XmQ1iM0_3mHtn/media/skills-repository/add-file-source-types.png?fit=max&auto=format&n=p9-XmQ1iM0_3mHtn&q=85&s=e6e12b129f1e04f1dbdf3bf8a97fbf10" alt="Add file dropdown showing Via text, Via URL, Via data URL, and Via upload options" width="594" height="286" data-path="media/skills-repository/add-file-source-types.png" />
</Frame>

After choosing a source type, an inline text input appears in the file tree for you to type the filename. Confirm with the checkmark. Once confirmed, the right pane opens the appropriate editor for that source type:

* **Text**: A free-form text area where you type or paste the file content.
* **URL**: A single text input to paste the URL, with a note that it is stored as a live reference.
* **Data URL**: A text area to paste the data URL.
* **Upload**: A file picker to select and upload the file directly.

For **text**, **URL**, and **data URL** files you can edit the content later by selecting the file in the tree. **Upload** files are stored and referred and cannot be edited in place -- delete and re-upload to replace them.

## Adding a file (cont. 1)

<Frame>
  <img src="https://mintcdn.com/bifrost/p9-XmQ1iM0_3mHtn/media/skills-repository/add-file-name-and-source-editor.png?fit=max&auto=format&n=p9-XmQ1iM0_3mHtn&q=85&s=48c0c3a61fe6ddb72f830e539aaa82a0" alt="New text file selected in the file tree with its source editor open in the right pane" width="1280" height="607" data-path="media/skills-repository/add-file-name-and-source-editor.png" />
</Frame>

## Creating a folder

Click **Add folder** and an inline text input appears with a `folder-name` placeholder. Type your folder name and confirm with the checkmark. The new folder appears in the tree immediately, with its own set of **Add file**, **Add folder** and **Upload folder** buttons.

<Frame>
  <img src="https://mintcdn.com/bifrost/p9-XmQ1iM0_3mHtn/media/skills-repository/create-folder.png?fit=max&auto=format&n=p9-XmQ1iM0_3mHtn&q=85&s=bf9d796d5cbb66dd883f0ffed44a522b" alt="Inline folder name input with placeholder and confirm/cancel buttons" width="546" height="154" data-path="media/skills-repository/create-folder.png" />
</Frame>

## Uploading a folder

Click **Upload folder** to bring in an entire directory from your machine. Bifrost preserves the folder structure and creates each file under its original relative path.

## Moving files and folders

In the context menu of any file you will find the **move** option. Clicking it opens a submenu listing every folder and subfolder in the tree. Pick the destination and the item moves there.

<Frame>
  <img src="https://mintcdn.com/bifrost/p9-XmQ1iM0_3mHtn/media/skills-repository/move-folder-dropdown.png?fit=max&auto=format&n=p9-XmQ1iM0_3mHtn&q=85&s=385cdb534b90eff58d23b90779607df8" alt="Move submenu listing available destination folders" width="814" height="1202" data-path="media/skills-repository/move-folder-dropdown.png" />
</Frame>

Moving a file or folder only changes its location in the tree. Stored file references stay intact, so you can reorganize without re-uploading anything.
