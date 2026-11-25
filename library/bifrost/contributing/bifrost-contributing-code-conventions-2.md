---
title: "Code Conventions: Testing Conventions"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/code-conventions.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Code Conventions: Testing Conventions."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-code-conventions.md
  - by-subject/bifrost/contributing/bifrost-contributing-code-conventions-3.md
---

# Code Conventions

> Source: https://docs.getbifrost.ai/contributing/code-conventions.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Code Conventions: Testing Conventions.

## Testing Conventions

### Go Tests

1. Test file naming: *_test.go
2. Test function naming: Test<FunctionName>
3. Table-driven tests for multiple cases

```go theme={null}
func TestProcessRequest(t *testing.T) {
    tests := []struct {
        name    string
        input   string
        want    string
        wantErr bool
    }{
        {"valid input", "test", "result", false},
        {"invalid input", "", "", true},
    }

    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            got, err := ProcessRequest(tt.input)
            if (err != nil) != tt.wantErr {
                t.Errorf("unexpected error: %v", err)
            }
            if got != tt.want {
                t.Errorf("got %s, want %s", got, tt.want)
            }
        })
    }
}
```

### Running Tests

```bash theme={null}
# Run all tests
make test-all

# Run specific test suite
make test-core PROVIDER=openai

# Run specific test case
make test-core PROVIDER=openai TESTCASE=TestName/SubTest
```

## Documentation Conventions

### MDX Files

1. Front matter
   ```mdx theme={null}
   ---
   title: "Feature Name"
   description: "Brief description of the feature"
   icon: "icon-name"
   ---
   ```

2. Headings - Use H2 (##) as top level in body

3. Code blocks - Always include language:  go

4. Links - Use relative paths: /features/caching

### Examples

````mdx theme={null}
---
title: "Semantic Caching"
description: "Intelligent response caching based on semantic similarity"
icon: "database"
---

## Overview

Semantic caching intelligently caches responses...

## Configuration

```yaml
plugins:
  semantic_cache:
    enabled: true
````

> [!NOTE]
>
> This is important information that needs highlighting.

## Benefits

* Reduces costs by 30-40%
* Improves latency for similar queries

```

## Pull Request Conventions

See [Raising a PR](https://docs.getbifrost.ai/contributing/raising-a-pr.md) for detailed guidelines. Key points:

1. **Commit messages**: Follow `[type]: description` format
2. **Package listing**: Always mention affected packages
3. **Changelog updates**: Update `changelog.md` for each affected package
4. **Tests**: Ensure all tests pass before opening PR
5. **Documentation**: Update docs if behavior changes

## Changelog Format

For each package you modify, update its `changelog.md` file at the top with:

```

\[type]: description [@Your Name](https://github.com/yourname)

````

**Example:**
```markdown
[feat]: add semantic caching support for image generation [@prathammaxim](https://github.com/prathammaxim)
[fix]: handle null pointer in response parsing [@username](https://github.com/username)
[refactor]: simplify model caching logic [@username](https://github.com/username)
````

File locations:

* core/changelog.md
* framework/changelog.md
* transports/changelog.md
* plugins/{plugin-name}/changelog.md

## Code Quality Standards

Before submitting code:

### Go Code

```bash theme={null}
# Format code
make fmt

# Run linter
make lint

# Run tests
make test-all
```

### TypeScript/React

* Use ESLint configuration from project
* Run npm run format for formatting
* Ensure TypeScript compilation succeeds

## Key Principles

1. Clarity - Code should be easy to understand
2. Consistency - Follow existing patterns in codebase
3. Testing - All code should have tests
4. Documentation - Document public APIs and complex logic
5. Simplicity - Avoid over-engineering
6. Performance - Consider performance implications of changes

## Common Pitfalls

❌ Don't:

* Submit PRs without running tests
* Use fmt.Println for logging (use logger)
* Ignore error handling
* Create huge functions (>100 lines)
* Mix refactoring with feature changes
* Forget to list affected packages in commit messages

✅ Do:

* Run make test-all before opening PR
* Use structured logging
* Handle all error cases
* Keep functions focused and testable
* Make logical, focused commits
* Always mention affected packages and changes
