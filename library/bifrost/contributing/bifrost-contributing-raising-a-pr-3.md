---
title: "Raising a Pull Request: Pull Request Title"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/raising-a-pr.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Raising a Pull Request: Pull Request Title."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-raising-a-pr.md
  - by-subject/bifrost/contributing/bifrost-contributing-raising-a-pr-2.md
  - by-subject/bifrost/contributing/bifrost-contributing-raising-a-pr-4.md
---

# Raising a Pull Request

> Source: https://docs.getbifrost.ai/contributing/raising-a-pr.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Raising a Pull Request: Pull Request Title.

## Pull Request Title

Keep PR titles concise and descriptive, following the same pattern:

```
[type]: Brief description of the change
```

Examples:

* [feat]: Add rate limiting to governance plugin
* [fix]: Resolve deadlock in MCP retry logic
* [refactor]: Simplify model caching mechanism
* [docs]: Update contribution guidelines for commit messages

## Pull Request Description

Use the following template for your PR description:

```markdown theme={null}
## Description

Brief explanation of what this PR does and why it's needed.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update
- [ ] Refactoring

## Affected Packages

List all packages/directories modified:
- core/providers/openai/
- transports/bifrost-http/server/
- plugins/governance/

## Changes Made

- Specific change 1
- Specific change 2
- Specific change 3

## Testing

Describe how you tested these changes:
- [ ] Unit tests added/updated
- [ ] Integration tests passed
- [ ] Manual testing completed

## Checklist

- [ ] Code follows the project's code style
- [ ] Tests are passing locally (`make test-all`)
- [ ] Documentation is updated if needed
- [ ] No breaking changes (or breaking changes are documented)
- [ ] Commit messages follow the format: `[type]: description`
- [ ] All affected packages are mentioned in commit messages

## Related Issues

Closes #123
Relates to #456
```

## Best Practices

### 1. Keep PRs Focused

* One feature or fix per PR when possible
* If multiple related changes, group them logically by package
* Avoid mixing refactoring with feature changes

### 2. Commit Messages Matter

❌ Bad:

```
Update file
```

✅ Good:

```
[fix]: Handle null pointer in OpenAI response parsing
```

❌ Bad:

```
[feat]: Major update to semantic cache
```

✅ Good:

```
[feat]: Add semantic cache initialization with retry logic

Changes:
- plugins/semanticcache/ - Add retry mechanism
- core/bifrost.go - Register cache handler
- docs/ - Add usage documentation
```

### 3. Include All Affected Packages

Always explicitly list which packages/directories are modified:

```
[fix]: Resolve SSE connection issues

Affected components:
- core/mcp/clientmanager.go - Add connection validation
- core/mcp/healthmonitor.go - Improve health checks
- core/mcp/utils.go - Fix retry context handling
```

### 4. Test Thoroughly

Before opening a PR:

```bash theme={null}
# Run all tests
make test-all

# Run specific test suite
make test-core PROVIDER=openai

# Format code
make fmt

# Lint code
make lint
```

### 5. Small, Reviewable PRs

* Aim for \<400 lines changed per PR
* If larger, break into logical commits
* Each commit should be independently reviewable

### 6. Update Documentation

* Update relevant .mdx files in /docs
* Add comments for complex logic
* Update README.md if behavior changes

## Code Review Checklist

Before requesting review, ensure:

✅ All commits follow [type]: description format
✅ All affected packages are explicitly mentioned
✅ No merge conflicts
✅ All tests pass (make test-all)
✅ Code is properly formatted (make fmt)
✅ No linting issues (make lint)
✅ Documentation is updated
✅ PR description is clear and complete

## During Code Review

* Respond to feedback promptly
* Push new commits for requested changes (don't force-push to avoid confusion)
* Mark conversations as resolved when addressed
* Ask for clarification if feedback is unclear

## Merging

Once approved:

* The maintainer will handle the merge
* Your commits will be preserved in the history
* Ensure your branch is up-to-date with dev before final approval

## Common Pitfalls to Avoid

1. ❌ Vague commit messages - Always be specific about what changed
2. ❌ Missing package information - Always list affected packages
3. ❌ Mixing concerns - Keep commits focused
4. ❌ Not running tests - Test locally before opening PR
5. ❌ Large PRs - Break into smaller, reviewable chunks
6. ❌ Not updating docs - If behavior changes, update documentation
