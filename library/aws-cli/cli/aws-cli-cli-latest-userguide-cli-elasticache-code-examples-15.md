---
title: "ElastiCache examples using AWS CLI: describe-cache-engine-versions (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use ElastiCache examples using AWS CLI: describe-cache-engine-versions (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-elasticache-code-examples-16.md
---

# ElastiCache examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_elasticache_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use ElastiCache examples using AWS CLI: describe-cache-engine-versions (cont. 2).

## describe-cache-engine-versions (cont. 2)

For more information, see [Engine versions and upgrading in ElastiCache](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/engine-versions.html) in the *Amazon ElastiCache User Guide*.
+  For API details, see [DescribeCacheEngineVersions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/describe-cache-engine-versions.html) in *AWS CLI Command Reference*.

## describe-cache-parameter-groups

<a name="elasticache_DescribeCacheParameterGroups_cli_topic"></a>

The following code example shows how to use describe-cache-parameter-groups.

AWS CLI
To describe a cache parameter group
The following describe-cache-parameter-groups example returns a list of cache parameter group descriptions.

```
aws elasticache describe-cache-parameter-groups \
    --cache-parameter-group-name {{"mygroup"}}
```
Output:

```
{
    "CacheParameterGroups": [
        {
            "CacheParameterGroupName": "mygroup",
            "CacheParameterGroupFamily": "redis5.0",
            "Description": " "
        }
    ]
}
```
For more information, see [Configuring Engine Parameters Using Parameter Groups](https://docs.aws.amazon.com/AmazonElastiCache/latest/mem-ug/ParameterGroups.html) in the *Elasticache User Guide*.
+  For API details, see [DescribeCacheParameterGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elasticache/describe-cache-parameter-groups.html) in *AWS CLI Command Reference*.

## describe-cache-parameters

<a name="elasticache_DescribeCacheParameters_cli_topic"></a>

The following code example shows how to use describe-cache-parameters.

AWS CLI
To describe cache parameters
The following describe-cache-parameters example returns the detailed parameter list for the specified cache parameter group.

```
aws elasticache describe-cache-parameters \
    --cache-parameter-group-name {{"myparamgroup"}}
```
Output:
