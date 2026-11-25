---
title: "Service Quotas examples using AWS CLI: request-service-quota-increase"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-quotas_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Service Quotas examples using AWS CLI: request-service-quota-increase."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-quotas-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-quotas-code-examples-4.md
---

# Service Quotas examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-quotas_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Service Quotas examples using AWS CLI: request-service-quota-increase.

## request-service-quota-increase

<a name="service-quotas_RequestServiceQuotaIncrease_cli_topic"></a>

The following code example shows how to use request-service-quota-increase.

AWS CLI
To request a service quota increase
The following request-service-quota-increase example requests an increase in the specified service quota.

```
aws service-quotas request-service-quota-increase \
    --service-code {{ec2}} \
    --quota-code {{L-20F13EBD}} \
    --desired-value {{2}}
```
Output:

```
{
    "RequestedQuota": {
        "Id": "d187537d15254312a9609aa51bbf7624u7W49tPO",
        "ServiceCode": "ec2",
        "ServiceName": "Amazon Elastic Compute Cloud (Amazon EC2)",
        "QuotaCode": "L-20F13EBD",
        "QuotaName": "Running Dedicated c5n Hosts",
        "DesiredValue": 2.0,
        "Status": "PENDING",
        "Created": 1580446904.067,
        "Requester": "{\"accountId\":\"123456789012\",\"callerArn\":\"arn:aws:iam::123456789012:root\"}",
        "QuotaArn": "arn:aws:servicequotas:us-west-2:123456789012:ec2/L-20F13EBD",
        "GlobalQuota": false,
        "Unit": "None"
    }
}
```
For more information, see [Requesting a quota increase](https://docs.aws.amazon.com/servicequotas/latest/userguide/request-quota-increase.html) in the *Service Quotas User Guide*.
+  For API details, see [RequestServiceQuotaIncrease](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/service-quotas/request-service-quota-increase.html) in *AWS CLI Command Reference*.
