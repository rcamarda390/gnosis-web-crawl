---
title: "Code Conventions"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/code-conventions.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Code Conventions."
relates_to: ["bifrost-contributing-code-conventions-2"]
---

# Code Conventions

> Source: https://docs.getbifrost.ai/contributing/code-conventions.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Code Conventions.

> Code style and convention guidelines for contributing to Bifrost.

## Commit Message Format

All commits to Bifrost should follow a standardized format. This ensures clear history and makes it easy to understand changes at a glance.

### Format

```
[type]: description

Optional body with more details
```

### Types

* **feat** - New feature
* **fix** - Bug fix
* **refactor** - Code refactoring (no feature change, no bug fix)
* **docs** - Documentation changes
* **test** - Test changes
* **chore** - Build, dependencies, tooling changes
* **perf** - Performance improvements

### Key Rule: Always List Affected Packages

For every commit, **explicitly mention all packages/directories that were modified**. This is crucial for understanding the scope of changes.

```
[fix]: Handle null pointer in model response

Affected packages:
- core/providers/openai/
- core/schemas/

Impact: Fixes intermittent crashes when provider returns malformed response
```

### Examples

**Good:**

```
[feat]: Add retry logic to MCP client manager

Implements exponential backoff for transient errors (connection timeouts, network issues).
Retries only for transient errors, fails immediately for permanent errors (auth, config).

Affected packages:
- core/mcp/clientmanager.go - Connection retry logic
- core/mcp/utils.go - Retry executor and error classification
- core/mcp/healthmonitor.go - Automatic reconnection

Tests:
- Added tests for retry backoff progression
- Added tests for error classification
```

**Better (if changes are significant to multiple packages):**

```
[feat]: Add resilient MCP connection handling

Commit 1: [feat]: MCP utils - Add retry executor with exponential backoff
Commit 2: [fix]: MCP client - Use retry logic for connection establishment
Commit 3: [feat]: MCP health monitor - Add automatic reconnection
```

## Go Code Conventions

### Style Guidelines

1. **Follow standard Go conventions**
   * Use `gofmt` for formatting
   * Run `make fmt` before committing

2. **Naming**
   * Use meaningful variable names
   * Avoid single letters except in loops
   * Use `camelCase` for variables and functions
   * Use `PascalCase` for exported types

3. **Comments**
   * Comment exported functions and types
   * Use clear, concise comments
   * Explain *why*, not *what*

4. **Error Handling**
   * Always check and handle errors
   * Provide context in error messages
   * Don't ignore errors with `_`

### Structure

```go theme={null}
// Exported functions first
func NewClient(config Config) (*Client, error) {
    // implementation
}

// Exported methods
func (c *Client) Do(ctx context.Context) error {
    // implementation
}

// Unexported helper functions
func (c *Client) validate() error {
    // implementation
}
```

### Documentation

Each package should have:

* A `package` comment
* Exported function/type comments
* Complex logic explanations

```go theme={null}
// Package mcp provides Model Context Protocol integration
// for connecting AI models to external tools and services.
package mcp

// Client manages connections to MCP servers.
type Client struct {
    // fields...
}

// Connect establishes a connection to the MCP server.
// Returns an error if the connection fails.
func (c *Client) Connect(ctx context.Context) error {
    // implementation
}
```

## TypeScript/React Code Conventions

### Style Guidelines

1. **Use TypeScript** - Avoid `any` types when possible

2. **Use functional components** - No class components

3. **Props interface**
   ```typescript theme={null}
   interface ButtonProps {
     onClick: () => void;
     children: React.ReactNode;
   }
   ```

4. **Naming**
   * Components: `PascalCase`
   * Functions/variables: `camelCase`
   * Constants: `UPPER_SNAKE_CASE`

### Structure

```typescript theme={null}
// Imports
import React from 'react';
import { useContext } from 'react';

// Types
interface Props {
  id: string;
  onSubmit: (data: FormData) => Promise<void>;
}

// Component
export const MyComponent: React.FC<Props> = ({ id, onSubmit }) => {
  return (
    <div>
      {/* implementation */}
    </div>
  );
};
```
