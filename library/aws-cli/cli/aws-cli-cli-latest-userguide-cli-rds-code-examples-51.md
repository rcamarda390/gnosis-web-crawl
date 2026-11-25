---
title: "Amazon RDS examples using AWS CLI: describe-db-proxy-targets"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon RDS examples using AWS CLI: describe-db-proxy-targets."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-50.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rds-code-examples-52.md
---

# Amazon RDS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rds_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon RDS examples using AWS CLI: describe-db-proxy-targets.

## describe-db-proxy-targets

<a name="rds_DescribeDbProxyTargets_cli_topic"></a>

The following code example shows how to use describe-db-proxy-targets.

AWS CLI
To describe DB proxy targets
The following describe-db-proxy-targets example returns information about DB proxy targets.

```
aws rds describe-db-proxy-targets \
    --db-proxy-name {{proxyExample}}
```
Output:

```
{
    "Targets": [
        {
            "Endpoint": "database1.ab0cd1efghij.us-west-2.rds.amazonaws.com",
            "TrackedClusterId": "database1",
            "RdsResourceId": "database1-instance-1",
            "Port": 3306,
            "Type": "RDS_INSTANCE",
            "Role": "READ_WRITE",
            "TargetHealth": {
                "State": "UNAVAILABLE",
                "Reason": "PENDING_PROXY_CAPACITY",
                "Description": "DBProxy Target is waiting for proxy to scale to desired capacity"
            }
        }
    ]
}
```
For more information, see [Viewing an RDS proxy](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy-viewing.html) in the *Amazon RDS User Guide* and [Viewing an RDS proxy](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/rds-proxy-viewing.html) in the *Amazon Aurora User Guide*.
+  For API details, see [DescribeDbProxyTargets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rds/describe-db-proxy-targets.html) in *AWS CLI Command Reference*.

## describe-db-recommendations

<a name="rds_DescribeDbRecommendations_cli_topic"></a>

The following code example shows how to use describe-db-recommendations.

AWS CLI
Example 1: To list all DB recommendations
The following describe-db-recommendations example lists all DB recommendations in your AWS account.

```
aws rds describe-db-recommendations
```
Output:
