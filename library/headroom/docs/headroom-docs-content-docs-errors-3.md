---
title: "Error Handling: Best Practices"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/errors.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Error Handling: Best Practices."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-errors.md
  - by-subject/headroom/docs/headroom-docs-content-docs-errors-2.md
---

# Error Handling

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/errors.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use Error Handling: Best Practices.

## Best Practices

1. Catch specific exceptions rather than broad Exception to avoid hiding real bugs
2. Don't rely on storage failures raising -- as of 0.37.0 they surface as the
   underlying driver's own exception, not StorageError (see above)
3. Validate on startup with client.validate_setup() to catch configuration issues early
4. Enable logging at WARNING level to see when compression falls back safely

```python
import logging
logging.basicConfig(level=logging.WARNING)
# WARNING:headroom.transforms.smart_crusher:SmartCrusher audit_safe: 1 protected
# row(s) could not be preserved through compression (...). Failing closed:
# returning original uncompressed.
```
