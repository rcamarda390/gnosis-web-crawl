---
title: "Amazon RDS examples using AWS CLI: describe-serverless-v2-platform-versions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: describe-serverless-v2-platform-versions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-65.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-67.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: describe-serverless-v2-platform-versions.

## describe-serverless-v2-platform-versions

<a name="rds_DescribeServerlessV2PlatformVersions_cli_topic"></a>

The following code example shows how to use describe-serverless-v2-platform-versions.

AWS CLI
To describe an Aurora Serverless v2 platform version
The following describe-serverless-v2-platform-versions example retrieves the details of platform version 3 for Aurora PostgreSQL.

```
aws rds describe-serverless-v2-platform-versions \
    --engine {{aurora-postgresql}} \
    --serverless-v2-platform-version {{3}}
```
Output:

```
{
    "ServerlessV2PlatformVersions": [
        {
            "ServerlessV2PlatformVersion": "3",
            "ServerlessV2PlatformVersionDescription": "Version 3 offering scaling up to 256 ACUs, and performance improvement up to 30% compared to version 2",
            "Engine": "aurora-postgresql",
            "ServerlessV2FeaturesSupport": {
                "MinCapacity": 0.0,
                "MaxCapacity": 256.0
            },
            "Status": "enabled",
            "IsDefault": false
        }
    ]
}
```
For more information, see [Checking the default platform version](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2-administration.html#aurora-serverless-v2-checking-default-platform-version) in the *Amazon Aurora User Guide*.
+  For API details, see [DescribeServerlessV2PlatformVersions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/describe-serverless-v2-platform-versions.html) in *AWS CLI Command Reference*.

## describe-source-regions

<a name="rds_DescribeSourceRegions_cli_topic"></a>

The following code example shows how to use describe-source-regions.

AWS CLI
To describe source Regions
The following describe-source-regions example retrieves details about all source AWS Regions. It also shows that automated backups can be replicated only from US West (Oregon) to the destination AWS Region, US East (N. Virginia).

```
aws rds describe-source-regions \
    --region {{us-east-1}}
```
Output:
