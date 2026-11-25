---
title: "Application Signals examples using AWS CLI: list-service-dependents"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-signals_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Application Signals examples using AWS CLI: list-service-dependents."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-signals-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-signals-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-application-signals-code-examples-8.md
---

# Application Signals examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_application-signals_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Application Signals examples using AWS CLI: list-service-dependents.

## list-service-dependents

<a name="application-signals_ListServiceDependents_cli_topic"></a>

The following code example shows how to use list-service-dependents.

AWS CLI
To return the list of dependents that invoked the specified service during the provided time range
The following list-service-dependents example returns the list of dependents that invoked the specified service during the provided time range.

```
aws application-signals list-service-dependents \
    --start-time {{1732021200}} \
    --end-time {{1732107600}} \
    --key-attributes {{Environment=generic:default,Name=PetSite,Type=Service}}
```
Output:

```
{
    "ServiceDependents": [{
        "OperationName": "",
        "DependentKeyAttributes": {
            "Identifier": "pet-api-canary-hao",
            "ResourceType": "AWS::Synthetics::Canary",
            "Type": "AWS::Resource"
        },
        "DependentOperationName": "",
        "MetricReferences": []
    }, {
        "OperationName": "",
        "DependentKeyAttributes": {
            "Identifier": "PetSite",
            "ResourceType": "AWS::Synthetics::Canary",
            "Type": "AWS::Resource"
        },
        "DependentOperationName": "",
        "MetricReferences": []
    }],
    "StartTime": "2024-12-24T05:00:00+00:00",
    "EndTime": "2024-12-25T06:00:01+00:00"
}
```
For more information, see [Application Signals](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Application-Monitoring-Sections.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [ListServiceDependents](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/application-signals/list-service-dependents.html) in *AWS CLI Command Reference*.

## list-service-level-objectives

<a name="application-signals_ListServiceLevelObjectives_cli_topic"></a>

The following code example shows how to use list-service-level-objectives.

AWS CLI
To return a list of SLOs created in this account.
The following list-service-level-objectives example returns a list of SLOs created in this account.

```
aws application-signals list-service-level-objectives
```
Output:

```
{
    "SloSummaries": [{
        "Arn": "arn:aws:application-signals:us-west-2:123456789012:slo/test",
        "Name": "test",
        "CreatedTime": "2024-12-24T22:01:21.116000+05:30"
    }]
}
```
For more information, see [Application Signals](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Application-Monitoring-Sections.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [ListServiceLevelObjectives](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/application-signals/list-service-level-objectives.html) in *AWS CLI Command Reference*.

## list-service-operations

<a name="application-signals_ListServiceOperations_cli_topic"></a>

The following code example shows how to use list-service-operations.

AWS CLI
To return a list of the operations of this service that have been discovered by Application Signals
The following list-service-operations example returns a list of the operations of this service that have been discovered by Application Signals.

```
aws application-signals list-service-operations \
    --start-time {{1735017423}} \
    --end-time {{1735103823}} \
    --key-attributes {{Environment=generic:default,Name=payforadoption,Type=Service}}
```
Output:
