---
title: "Application Auto Scaling examples using AWS CLI: describe-scaling-activities (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-auto-scaling_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Application Auto Scaling examples using AWS CLI: describe-scaling-activities (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-auto-scaling-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-auto-scaling-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-auto-scaling-code-examples-5.md
---

# Application Auto Scaling examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-auto-scaling_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Application Auto Scaling examples using AWS CLI: describe-scaling-activities (cont. 1).

## describe-scaling-activities (cont. 1)

```
{
    "ScalingActivities": [
        {
            "ScalableDimension": "dynamodb:table:WriteCapacityUnits",
            "Description": "Setting write capacity units to 10.",
            "ResourceId": "table/my-table",
            "ActivityId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "StartTime": 1561574415.086,
            "ServiceNamespace": "dynamodb",
            "EndTime": 1561574449.51,
            "Cause": "maximum capacity was set to 10",
            "StatusMessage": "Successfully set write capacity units to 10. Change successfully fulfilled by dynamodb.",
            "StatusCode": "Successful"
        },
        {
            "ScalableDimension": "dynamodb:table:WriteCapacityUnits",
            "Description": "Setting min capacity to 5 and max capacity to 10",
            "ResourceId": "table/my-table",
            "ActivityId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "StartTime": 1561574414.644,
            "ServiceNamespace": "dynamodb",
            "Cause": "scheduled action name my-second-scheduled-action was triggered",
            "StatusMessage": "Successfully set min capacity to 5 and max capacity to 10",
            "StatusCode": "Successful"
        },
        {
            "ScalableDimension": "dynamodb:table:WriteCapacityUnits",
            "Description": "Setting write capacity units to 15.",
            "ResourceId": "table/my-table",
            "ActivityId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "StartTime": 1561574108.904,
            "ServiceNamespace": "dynamodb",
            "EndTime": 1561574140.255,
            "Cause": "minimum capacity was set to 15",
            "StatusMessage": "Successfully set write capacity units to 15. Change successfully fulfilled by dynamodb.",
            "StatusCode": "Successful"
        },
        {
            "ScalableDimension": "dynamodb:table:WriteCapacityUnits",
            "Description": "Setting min capacity to 15 and max capacity to 20",
            "ResourceId": "table/my-table",
            "ActivityId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
            "StartTime": 1561574108.512,
            "ServiceNamespace": "dynamodb",
            "Cause": "scheduled action name my-first-scheduled-action was triggered",
            "StatusMessage": "Successfully set min capacity to 15 and max capacity to 20",
            "StatusCode": "Successful"
        }
    ]
}
```

## describe-scaling-activities (cont. 2)

For more information, see [Scaling activities for Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-scaling-activities.html) in the *Application Auto Scaling User Guide*.
+  For API details, see [DescribeScalingActivities](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/application-autoscaling/describe-scaling-activities.html) in *AWS CLI Command Reference*.

## describe-scaling-policies

<a name="application-auto-scaling_DescribeScalingPolicies_cli_topic"></a>

The following code example shows how to use describe-scaling-policies.

AWS CLI
To describe scaling policies
The following describe-scaling-policies example describes the scaling policies for the ecs service namespace.

```
aws application-autoscaling describe-scaling-policies \
    --service-namespace {{ecs}}
```
Output:
