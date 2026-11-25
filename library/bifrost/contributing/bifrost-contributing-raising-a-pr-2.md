---
title: "Raising a Pull Request: Changelog Examples"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/raising-a-pr.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Raising a Pull Request: Changelog Examples."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-raising-a-pr.md
  - by-subject/bifrost/contributing/bifrost-contributing-raising-a-pr-3.md
---

# Raising a Pull Request

> Source: https://docs.getbifrost.ai/contributing/raising-a-pr.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Raising a Pull Request: Changelog Examples.

## Changelog Examples

Good Examples:

```markdown theme={null}
[feat]: add exponential backoff retry mechanism [@prathammaxim](https://github.com/prathammaxim)
[fix]: handle null pointer in OpenAI response parsing [@contributor](https://github.com/contributor)
[perf]: optimize model lookup with hash map [@contributor](https://github.com/contributor)
```

Poor Examples (avoid):

```markdown theme={null}
- update stuff
- minor changes
- fix bug
- added new thing
```

## How to Add Changelog Entries

1. Edit the changelog.md file in the affected package
2. Add new entry at the TOP of the file (most recent first)
3. Follow the exact format: [type]: description [@name](https://github.com/user)
4. Include your author link (optional but recommended)

Example: Before and After

Before:

```markdown theme={null}
[feat]: added image generation request and response support
[chore]: added case-insensitive helper methods
```

After (with new entry at top):

```markdown theme={null}
[fix]: handle connection timeout in retry logic [@your-name](https://github.com/your-name)
[feat]: add exponential backoff for transient errors [@your-name](https://github.com/your-name)
[feat]: added image generation request and response support
[chore]: added case-insensitive helper methods
```

## Multiple Package Changes

When your PR affects multiple packages, add entries to each package's changelog.md:

Example Multi-Package Changelog:

core/changelog.md:

```markdown theme={null}
[feat]: add retry executor with exponential backoff [@contributor](https://github.com/contributor)
```

transports/changelog.md:

```markdown theme={null}
[fix]: apply retry logic to connection establishment [@contributor](https://github.com/contributor)
```

plugins/governance/changelog.md:

```markdown theme={null}
[chore]: update core dependency to latest version
```

## What to Include in Changelog

✅ Do include:

* Bug fixes that affect users
* New features
* Breaking changes
* Performance improvements
* Significant refactoring
* Documentation improvements

❌ Don't include:

* Internal code cleanup with no user impact
* Typo fixes in comments only
* Build system changes (unless significant)
* Minor test-only changes

## Changelog Best Practices

1. Add entries at the TOP of the changelog.md file (most recent first)
2. One entry per logical change - Don't combine unrelated changes
3. Keep descriptions concise - Under 100 characters
4. Use consistent format - [type]: description
5. Include your GitHub link - Helps recognize contributors
6. Update all affected package changelogs - Don't forget secondary packages
7. Add changelog entry with your commit - Don't wait until the end

## Format Consistency Rules

DO's:

* ✅ Use square brackets: [feat]
* ✅ Use colon separator: [feat]:
* ✅ Start with lowercase (unless proper noun)
* ✅ Be specific and concise
* ✅ Include GitHub profile link
* ✅ Add new entries at the top

DON'Ts:

* ❌ Don't use parentheses: (feat) or braces {feat}
* ❌ Don't use multiple spaces
* ❌ Don't mix formats in the same file
* ❌ Don't add entries at the bottom
* ❌ Don't use vague descriptions

## Complete PR Example with Changelogs

If your PR adds retry logic to multiple packages:

```
Commit: [feat]: Add retry logic with exponential backoff

Modified files:
- core/mcp/utils.go ← add retry executor
- core/mcp/clientmanager.go ← use retry logic

Update changelogs:

1. core/changelog.md:
   [feat]: add exponential backoff retry mechanism [@your-name](https://github.com/your-name)

2. transports/changelog.md:
   [fix]: apply retry logic to connection establishment [@your-name](https://github.com/your-name)
```

## Changelog Review Checklist

Before submitting a PR, verify:

* [ ] All packages modified have changelog entries
* [ ] Format is correct: [type]: description [@name](https://github.com/user)
* [ ] Entries are added at TOP of the file
* [ ] Author GitHub link is included
* [ ] Description is clear and concise (under 100 chars)
* [ ] Type is one of: feat, fix, refactor, docs, test, chore, perf
* [ ] Entries are added with the commit (not after)
