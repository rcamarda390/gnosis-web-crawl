---
title: "AWS Config examples using AWS CLI: get-resource-config-history (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Config examples using AWS CLI: get-resource-config-history (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-config-service-code-examples-9.md
---

# AWS Config examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_config-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Config examples using AWS CLI: get-resource-config-history (cont. 1).

## get-resource-config-history (cont. 1)

```
{
    "configurationItems": [
        {
            "version": "1.3",
            "accountId": "123456789012",
            "configurationItemCaptureTime": "2024-01-15T10:30:00.123000-08:00",
            "configurationItemStatus": "OK",
            "configurationStateId": "1705343400123",
            "configurationItemMD5Hash": "",
            "arn": "arn:aws:ec2:us-west-2:123456789012:instance/i-1a2b3c4d",
            "resourceType": "AWS::EC2::Instance",
            "resourceId": "i-1a2b3c4d",
            "awsRegion": "us-west-2",
            "availabilityZone": "us-west-2a",
            "resourceCreationTime": "2024-01-10T08:00:00.000000-08:00",
            "tags": {
                "Name": "MyInstance"
            },
            "relatedEvents": [],
            "relationships": [
                {
                    "resourceType": "AWS::EC2::SecurityGroup",
                    "resourceId": "sg-1a2b3c4d",
                    "relationshipName": "Is associated with SecurityGroup"
                }
            ],
            "configuration": "{\"instanceId\":\"i-1a2b3c4d\",\"instanceType\":\"t2.micro\",\"state\":{\"code\":16,\"name\":\"running\"}}",
            "supplementaryConfiguration": {},
            "recordingFrequency": "CONTINUOUS"
        }
    ]
}
```
For more information, see [Components of a Configuration Item](https://docs.aws.amazon.com/config/latest/developerguide/config-item-table.html) in the *AWS Config Developer Guide*.
+  For API details, see [GetResourceConfigHistory](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/get-resource-config-history.html) in *AWS CLI Command Reference*.

## get-status

<a name="config-service_GetStatus_cli_topic"></a>

The following code example shows how to use get-status.

AWS CLI
To get the status for AWS Config
The following get-status example returns the status of the delivery channel and configuration recorder.

```
aws configservice get-status
```
Output:

```
Configuration Recorders:

name: default
recorder: ON
last status: SUCCESS

Delivery Channels:

name: default
last stream delivery status: SUCCESS
last history delivery status: SUCCESS
last snapshot delivery status: SUCCESS
```
For more information, see [Setting Up AWS Config with the AWS CLI](https://docs.aws.amazon.com/config/latest/developerguide/gs-cli.html) in the *AWS Config Developer Guide*.
+  For API details, see [GetStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/get-status.html) in *AWS CLI Command Reference*.

## list-discovered-resources

<a name="config-service_ListDiscoveredResources_cli_topic"></a>

The following code example shows how to use list-discovered-resources.

AWS CLI
To list resources that AWS Config has discovered
The following list-discovered-resources example lists the EC2 instances that AWS Config has discovered.

```
aws configservice list-discovered-resources \
    --resource-type {{AWS::EC2::Instance}}
```
Output:

```
{
    "resourceIdentifiers": [
        {
            "resourceType": "AWS::EC2::Instance",
            "resourceId": "i-1a2b3c4d"
        },
        {
            "resourceType": "AWS::EC2::Instance",
            "resourceId": "i-2a2b3c4d"
        },
        {
            "resourceType": "AWS::EC2::Instance",
            "resourceId": "i-3a2b3c4d"
        }
    ]
}
```
For more information, see [Looking Up Resources That Are Discovered by AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/looking-up-discovered-resources.html) in the *AWS Config Developer Guide*.
+  For API details, see [ListDiscoveredResources](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/configservice/list-discovered-resources.html) in *AWS CLI Command Reference*.
