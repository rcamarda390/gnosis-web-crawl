---
title: "Writing Go Plugins: What happens if I forget to rebuild a plugin?"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins: What happens if I forget to rebuild a plugin?."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-18.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins: What happens if I forget to rebuild a plugin?.

## What happens if I forget to rebuild a plugin?

You'll see errors like:

```
plugin: symbol Init not found in plugin github.com/you/plugin
plugin was built with a different version of package github.com/maximhq/bifrost/core
```

Solution: Rebuild the plugin with the correct core version. See the Version Mismatch Errors troubleshooting section for detailed diagnosis steps using go version -m.

## How do I test plugins before production deployment?

Multi-stage testing approach:

1. Unit Tests - Test plugin logic in isolation
   ```go theme={null}
   func TestPreHook(t *testing.T) {
       req := &schemas.BifrostRequest{...}
       modifiedReq, shortCircuit, err := PreLLMHook(&ctx, req)
       assert.NoError(t, err)
       assert.Nil(t, shortCircuit)
   }
   ```

2. Integration Tests - Load plugin in test Bifrost instance
   ```bash theme={null}
   # Start test Bifrost with plugin
   ./bifrost-http --config test-config.json

   # Run test requests
   curl -X POST http://localhost:8080/v1/chat/completions ...
   ```

3. Staging Environment - Deploy to staging with production-like load

4. Canary Deployment - Gradually roll out to production

## Can I hot-reload plugins without restarting Bifrost?

Yes! Bifrost supports hot-reloading plugins at runtime. You can update plugin configurations or reload plugin code without restarting the entire Bifrost instance.

## How do I debug plugin loading issues?

Enable verbose logging:

```json theme={null}
{
  "client": {
    "enable_logging": true
  },
  "plugins": [
    {
      "enabled": true,
      "name": "my-plugin",
      "path": "./plugins/my-plugin.so",
      "config": {}
    }
  ]
}
```

For verbose plugin-loader logs, set BIFROST_LOG_LEVEL=debug in the environment.

Check plugin symbols:

```bash theme={null}
# List symbols exported by plugin
go tool nm my-plugin.so | grep -E 'Init|GetName|PreLLMHook|PreMCPHook|PreMCPConnectionHook|PostMCPHook|PostMCPConnectionHook'
```

Verify Go version:

```bash theme={null}
# Check Go version used to build plugin
go version -m my-plugin.so
```

Common debugging steps:

1. Verify file exists and has correct permissions
2. Check Go version matches Bifrost
3. Confirm core package version matches
4. Ensure all required symbols are exported
5. Review Bifrost logs for detailed error messages

## Need Help?

* Discord Community: [Join our Discord](https://discord.gg/exN5KAydbU)
* GitHub Issues: [Report bugs or request features](https://github.com/maximhq/bifrost/issues)
* Documentation: [Browse all docs](by-subject/bifrost/general/bifrost-index.md)
