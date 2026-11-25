---
title: "App Runner examples using AWS CLI: resume-service (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_apprunner_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use App Runner examples using AWS CLI: resume-service (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apprunner-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apprunner-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-apprunner-code-examples-15.md
---

# App Runner examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_apprunner_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use App Runner examples using AWS CLI: resume-service (cont. 1).

## resume-service (cont. 1)

```
{
    "OperationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "Service": {
        "CreatedAt": "2020-11-20T19:05:25Z",
        "UpdatedAt": "2020-11-23T12:41:37Z",
        "ServiceArn": "arn:aws:apprunner:us-west-2:123456789012:service/python-app/8fe1e10304f84fd2b0df550fe98a71fa",
        "ServiceId": "8fe1e10304f84fd2b0df550fe98a71fa",
        "ServiceName": "python-app",
        "ServiceUrl": "psbqam834h.us-west-2.awsapprunner.com",
        "SourceConfiguration": {
            "AuthenticationConfiguration": {
                "ConnectionArn": "arn:aws:apprunner:us-west-2:123456789012:connection/my-github-connection/e7656250f67242d7819feade6800f59e"
            },
            "AutoDeploymentsEnabled": true,
            "CodeRepository": {
                "CodeConfiguration": {
                    "CodeConfigurationValues": {
                        "BuildCommand": "pip install -r requirements.txt",
                        "Port": "8080",
                        "Runtime": "PYTHON_3",
                        "RuntimeEnvironmentVariables": {
                            "NAME": "Jane"
                        },
                        "StartCommand": "python server.py"
                    },
                    "ConfigurationSource": "Api"
                },
                "RepositoryUrl": "https://github.com/my-account/python-hello",
                "SourceCodeVersion": {
                    "Type": "BRANCH",
                    "Value": "main"
                }
            }
        },
        "Status": "OPERATION_IN_PROGRESS",
        "InstanceConfiguration": {
            "Cpu": "1 vCPU",
            "Memory": "3 GB"
        }
    }
}
```
For more information, see [Pausing and resuming an App Runner service](https://docs.aws.amazon.com/apprunner/latest/dg/manage-pause.html) in the *AWS App Runner Developer Guide*.

## resume-service (cont. 2)

+  For API details, see [ResumeService](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apprunner/resume-service.html) in *AWS CLI Command Reference*.

## start-deployment

<a name="apprunner_StartDeployment_cli_topic"></a>

The following code example shows how to use start-deployment.

AWS CLI
To initiate a manual deployment
The following start-deployment example performs a manual deployment to an App Runner service.

```
aws apprunner start-deployment \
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
    "OperationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Deploying a new application version to App Runner](https://docs.aws.amazon.com/apprunner/latest/dg/manage-deploy.html) in the *AWS App Runner Developer Guide*.
+  For API details, see [StartDeployment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apprunner/start-deployment.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="apprunner_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add tags to an App Runner service
The following tag-resource example adds two tags to an App Runner service.

```
aws apprunner tag-resource \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "ResourceArn": "arn:aws:apprunner:us-west-2:123456789012:service/python-app/8fe1e10304f84fd2b0df550fe98a71fa",
    "Tags": [
        {
            "Key": "Department",
            "Value": "Retail"
        },
        {
            "Key": "CustomerId",
            "Value": "56439872357912"
        }
    ]
}
```
This command produces no output.
For more information, see [Authorization based on App Runner tags](https://docs.aws.amazon.com/apprunner/latest/dg/security_iam_service-with-iam.html#security_iam_service-with-iam-tags) in the *AWS App Runner Developer Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/apprunner/tag-resource.html) in *AWS CLI Command Reference*.
