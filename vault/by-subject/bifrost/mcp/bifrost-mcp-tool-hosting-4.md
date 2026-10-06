---
title: "Tool Hosting: Best Practices"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/tool-hosting.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Tool Hosting: Best Practices."
relates_to: ["bifrost-mcp-tool-hosting", "bifrost-mcp-tool-hosting-3"]
---

# Tool Hosting

> Source: https://docs.getbifrost.ai/mcp/tool-hosting.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Tool Hosting: Best Practices.

## Best Practices

<AccordionGroup>
  <Accordion title="Validate inputs">
    Always validate arguments before processing:

    ```go theme={null}
    func handler(args any) (string, error) {
        m, ok := args.(map[string]interface{})
        if !ok {
            return "", fmt.Errorf("expected object arguments")
        }

        required := []string{"field1", "field2"}
        for _, field := range required {
            if _, exists := m[field]; !exists {
                return "", fmt.Errorf("missing required field: %s", field)
            }
        }
        // ...
    }
    ```
  </Accordion>

  <Accordion title="Return structured data">
    Return JSON for complex responses:

    ```go theme={null}
    func handler(args any) (string, error) {
        result := map[string]interface{}{
            "status": "success",
            "data": []string{"item1", "item2"},
            "count": 2,
        }
        bytes, _ := json.Marshal(result)
        return string(bytes), nil
    }
    ```
  </Accordion>

  <Accordion title="Handle timeouts">
    Use context for long-running operations:

    ```go theme={null}
    func handler(args any) (string, error) {
        ctx, cancel := context.WithTimeout(context.Background(), 10*time.Second)
        defer cancel()

        result, err := longOperation(ctx)
        if errors.Is(err, context.DeadlineExceeded) {
            return "", fmt.Errorf("operation timed out")
        }
        return result, err
    }
    ```
  </Accordion>

  <Accordion title="Log for debugging">
    Add logging for troubleshooting:

    ```go theme={null}
    func handler(args any) (string, error) {
        log.Printf("Tool called with args: %+v", args)

        result, err := doWork(args)
        if err != nil {
            log.Printf("Tool error: %v", err)
            return "", err
        }

        log.Printf("Tool result: %s", result)
        return result, nil
    }
    ```
  </Accordion>
</AccordionGroup>

***

## Comparison with External MCP Servers

| Aspect | Tool Hosting (In-Process) | External MCP Server |
| - | - | - |
| Latency | \~0.1ms (no network) | 10-500ms (network dependent) |
| Deployment | Part of your app | Separate process/service |
| Language | Go only | Any language |
| Configuration | Code only | config.json, API, or UI |
| State Access | Direct access | Via APIs |
| Scaling | Scales with app | Independent scaling |

***

## Next Steps

<CardGroup cols={2}>
  <Card title="Tool Execution" icon="play" href="./tool-execution">
    Learn how tool execution works
  </Card>

  <Card title="Agent Mode" icon="robot" href="./agent-mode">
    Enable auto-execution for hosted tools
  </Card>
</CardGroup>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
