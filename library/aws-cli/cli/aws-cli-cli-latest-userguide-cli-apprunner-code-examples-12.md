---
title: "App Runner examples using AWS CLI: list-operations"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_apprunner_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use App Runner examples using AWS CLI: list-operations."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apprunner-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apprunner-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apprunner-code-examples-13.md
---

# App Runner examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_apprunner_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use App Runner examples using AWS CLI: list-operations.

## list-operations

<a name="apprunner_ListOperations_cli_topic"></a>

The following code example shows how to use list-operations.

AWS CLI
To list operations that occurred on a servicee
The following list-operations example lists all operations that occurred on an App Runner service so far. In this example, the service is new and only a single operation of type CREATE_SERVICE has occurred.

```
aws apprunner list-operations \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "ServiceArn": "arn:aws:apprunner:us-west-2:123456789012:service/python-app/8fe1e10304f84fd2b0df550fe98a71fa"
}
```
Output:

```
{
    "OperationSummaryList": [
        {
            "EndedAt": 1606156217,
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "StartedAt": 1606156014,
            "Status": "SUCCEEDED",
            "TargetArn": "arn:aws:apprunner:us-west-2:123456789012:service/python-app/8fe1e10304f84fd2b0df550fe98a71fa",
            "Type": "CREATE_SERVICE",
            "UpdatedAt": 1606156217
        }
    ]
}
```
For more information, see [Tracking App Runner service activity](https://docs.aws.amazon.com/apprunner/latest/dg/monitor-activity.html) in the *AWS App Runner Developer Guide*.
+  For API details, see [ListOperations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apprunner/list-operations.html) in *AWS CLI Command Reference*.

## list-services

<a name="apprunner_ListServices_cli_topic"></a>

The following code example shows how to use list-services.

AWS CLI
To get a paginated listing of App Runner services
The following list-services example lists all App Runner services in the AWS account. Up to two services are listed in each response. This example shows the first request. The response includes two results and a token that can be used in the next request. When a subsequent response doesn't include a token, all services have been listed.

```
aws apprunner list-services \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "MaxResults": 2
}
```
Output:

## list-services (cont. 1)

```
{
    "NextToken": "eyJDdXN0b21lckFjY291bnRJZCI6IjI3MDIwNTQwMjg0NSIsIlNlcnZpY2VTdGF0dXNDb2RlIjoiUFJPVklTSU9OSU5HIiwiSGFzaEtleSI6IjI3MDIwNTQwMjg0NSNhYjhmOTRjZmUyOWE0NjBmYjg3NjBhZmQyZWU4NzU1NSJ9",
    "ServiceSummaryList": [
        {
            "CreatedAt": "2020-11-20T19:05:25Z",
            "UpdatedAt": "2020-11-23T12:41:37Z",
            "ServiceArn": "arn:aws:apprunner:us-west-2:123456789012:service/python-app/8fe1e10304f84fd2b0df550fe98a71fa",
            "ServiceId": "8fe1e10304f84fd2b0df550fe98a71fa",
            "ServiceName": "python-app",
            "ServiceUrl": "psbqam834h.us-west-2.awsapprunner.com",
            "Status": "RUNNING"
        },
        {
            "CreatedAt": "2020-11-06T23:15:30Z",
            "UpdatedAt": "2020-11-23T13:21:22Z",
            "ServiceArn": "arn:aws:apprunner:us-west-2:123456789012:service/golang-container-app/ab8f94cfe29a460fb8760afd2ee87555",
            "ServiceId": "ab8f94cfe29a460fb8760afd2ee87555",
            "ServiceName": "golang-container-app",
            "ServiceUrl": "e2m8rrrx33.us-west-2.awsapprunner.com",
            "Status": "RUNNING"
        }
    ]
}
```
For more information, see [Managing your App Runner service](https://docs.aws.amazon.com/apprunner/latest/dg/manage.html) in the *AWS App Runner Developer Guide*.
+  For API details, see [ListServices](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apprunner/list-services.html) in *AWS CLI Command Reference*.
