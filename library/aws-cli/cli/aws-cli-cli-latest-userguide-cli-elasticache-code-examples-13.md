---
title: "ElastiCache examples using AWS CLI: describe-cache-engine-versions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ElastiCache examples using AWS CLI: describe-cache-engine-versions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-14.md
---

# ElastiCache examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ElastiCache examples using AWS CLI: describe-cache-engine-versions.

## describe-cache-engine-versions

<a name="elasticache_DescribeCacheEngineVersions_cli_topic"></a>

The following code example shows how to use describe-cache-engine-versions.

AWS CLI
To describe a cache engine version
The following describe-cache-engine-versions example returns a list of the available cache engines and their versions.

```
aws elasticache describe-cache-engine-versions \
    --engine {{"Redis"}}
```
Output:
