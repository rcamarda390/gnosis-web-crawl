---
title: "Application Signals examples using AWS CLI: delete-service-level-objective"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-signals_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Application Signals examples using AWS CLI: delete-service-level-objective."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-signals-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-signals-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-signals-code-examples-5.md
---

# Application Signals examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-signals_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Application Signals examples using AWS CLI: delete-service-level-objective.

## delete-service-level-objective

<a name="application-signals_DeleteServiceLevelObjective_cli_topic"></a>

The following code example shows how to use delete-service-level-objective.

AWS CLI
To delete the specified service level objective.
The following delete-service-level-objective example deletes the specified service level objective.

```
aws application-signals delete-service-level-objective \
    --id {{"arn:aws:application-signals:us-west-2:123456789012:slo/SLOName"}}
```
This command produces no output.
For more information, see [Application Signals](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Application-Monitoring-Sections.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [DeleteServiceLevelObjective](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/application-signals/delete-service-level-objective.html) in *AWS CLI Command Reference*.

## get-service-level-objective

<a name="application-signals_GetServiceLevelObjective_cli_topic"></a>

The following code example shows how to use get-service-level-objective.

AWS CLI
To return information about one SLO created in the account
The following get-service-level-objective example returns information about one SLO created in the account.

```
aws application-signals get-service-level-objective \
    --id {{"arn:aws:application-signals:us-west-2:123456789012:slo/SLOName"}}
```
Output:

## get-service-level-objective (cont. 1)

```
{
    "Slo": {
        "Arn": "arn:aws:application-signals:us-west-2:123456789012:slo/SLOName",
        "Name": "SLOName",
        "Description": "Description of your SLO",
        "CreatedTime": "2024-12-24T22:19:18.624000+05:30",
        "LastUpdatedTime": "2024-12-24T22:19:55.280000+05:30",
        "Sli": {
            "SliMetric": {
                "MetricDataQueries": [{
                    "Id": "m1",
                    "MetricStat": {
                        "Metric": {
                            "Namespace": "AWS/EC2",
                            "MetricName": "CPUUtilization",
                            "Dimensions": [{
                                "Name": "InstanceId",
                                "Value": "i-0e0987654321522"
                            }]
                        },
                        "Period": 60,
                        "Stat": "Average"
                    },
                    "ReturnData": true
                }]
            },
            "MetricThreshold": 200.0,
            "ComparisonOperator": "LessThanOrEqualTo"
        },
        "EvaluationType": "PeriodBased",
        "Goal": {
            "Interval": {
                "RollingInterval": {
                    "DurationUnit": "DAY",
                    "Duration": 7
                }
            },
            "AttainmentGoal": 99.0,
            "WarningThreshold": 50.0
        }
    }
}
```
For more information, see [Application Signals](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Application-Monitoring-Sections.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [GetServiceLevelObjective](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/application-signals/get-service-level-objective.html) in *AWS CLI Command Reference*.

## get-service

<a name="application-signals_GetService_cli_topic"></a>

The following code example shows how to use get-service.

AWS CLI
To return information about a service discovered by Application Signals
The following get-service example returns information about a service discovered by Application Signals.

```
aws application-signals get-service \
    --start-time {{1732704000}} \
    --end-time {{1732714500}} \
    --key-attributes {{Environment=lambda:default,Name=hello-world-python,Type=Service}}
```
Output:
