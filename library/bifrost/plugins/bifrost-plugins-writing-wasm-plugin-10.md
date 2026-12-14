---
title: "Writing WASM Plugins (Deprecated): pre\\_hook"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing WASM Plugins (Deprecated): pre\\_hook."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-9.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-11.md
---

# Writing WASM Plugins (Deprecated)

> Source: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing WASM Plugins (Deprecated): pre\_hook.

## pre\_hook

Input:

```json theme={null}
{
  "context": { "request_id": "abc-123" },
  "request": {
    "provider": "openai",
    "model": "gpt-4",
    "input": [{ "role": "user", "content": "Hello" }],
    "params": { "temperature": 0.7 }
  }
}
```

Output:

```json theme={null}
{
  "context": { "request_id": "abc-123", "plugin_processed": true },
  "request": { ... },
  "short_circuit": null,
  "has_short_circuit": false,
  "error": ""
}
```

To short-circuit with a response:

```json theme={null}
{
  "context": { ... },
  "request": null,
  "short_circuit": {
    "response": {
      "chat_response": {
        "id": "mock-123",
        "model": "gpt-4",
        "choices": [{ "index": 0, "message": { "role": "assistant", "content": "Mock response" } }]
      }
    }
  },
  "has_short_circuit": true,
  "error": ""
}
```

## post\_hook

Input:

```json theme={null}
{
  "context": { "request_id": "abc-123" },
  "response": {
    "chat_response": {
      "id": "chatcmpl-123",
      "model": "gpt-4",
      "choices": [{ "index": 0, "message": { "role": "assistant", "content": "Hello!" } }],
      "usage": { "prompt_tokens": 5, "completion_tokens": 10, "total_tokens": 15 }
    }
  },
  "error": {},
  "has_error": false
}
```

Output:

```json theme={null}
{
  "context": { "request_id": "abc-123", "post_processed": true },
  "response": { ... },
  "error": {},
  "has_error": false,
  "hook_error": ""
}
```

## Configuration

Configure your WASM plugin in Bifrost's config.json:

```json theme={null}
{
  "plugins": [
    {
      "path": "/path/to/plugin.wasm",
      "name": "my-wasm-plugin",
      "enabled": true,
      "config": {
        "custom_option": "value"
      }
    }
  ]
}
```

You can also load plugins from URLs:

```json theme={null}
{
  "plugins": [
    {
      "path": "https://example.com/plugins/my-plugin.wasm",
      "name": "my-wasm-plugin",
      "enabled": true
    }
  ]
}
```

## Limitations vs Native Plugins

WASM plugins have some trade-offs compared to native Go plugins:

| Aspect | Native (.so) | WASM |
| - | - | - |
| Performance | Fastest (in-process) | JSON serialization overhead |
| Cross-platform | Build per platform | Single binary everywhere |
| Version matching | Exact Go/package match required | No version requirements |
| Memory | Shared process memory | Linear memory (limited) |
| Languages | Go only | TypeScript, Go, Rust, etc. |
| Debugging | Full Go tooling | Limited debugging support |
| Security | Full process access | Sandboxed execution |

## Source Code Reference

Complete hello-world examples are available in the Bifrost repository:

* TypeScript: [examples/plugins/hello-world-wasm-typescript](https://github.com/maximhq/bifrost/tree/main/examples/plugins/hello-world-wasm-typescript)
* Go (TinyGo): [examples/plugins/hello-world-wasm-go](https://github.com/maximhq/bifrost/tree/main/examples/plugins/hello-world-wasm-go)
* Rust: [examples/plugins/hello-world-wasm-rust](https://github.com/maximhq/bifrost/tree/main/examples/plugins/hello-world-wasm-rust)

## Troubleshooting

### Module fails to load

Error: failed to instantiate WASM module

Solution: Ensure all required exports are present. Use a WASM inspection tool:

```bash theme={null}
# List exports
wasm-objdump -x plugin.wasm | grep -A 20 "Export"
```

### Memory allocation errors

Error: out of memory or invalid memory access

Solution:

* Increase heap size in your allocator
* Ensure you're freeing memory after use
* Check for memory leaks in long-running plugins

### JSON parsing errors

Error: failed to parse input JSON

Solution:

* Validate your JSON structures match expected schemas
* Handle optional/nullable fields properly
* Add error logging to identify malformed data

### Build errors (TinyGo)

Error: package not supported by TinyGo

Solution: TinyGo doesn't support all Go standard library packages. Avoid:

* reflect (limited support)
* net/http (use raw JSON instead)
* Complex generics

### Build errors (Rust)

Error: cannot find -lc

Solution: For wasm32-unknown-unknown target, don't link to libc. Ensure your Cargo.toml doesn't require native dependencies.
