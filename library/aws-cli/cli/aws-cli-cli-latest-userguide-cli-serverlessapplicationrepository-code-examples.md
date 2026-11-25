---
title: "AWS Serverless Application Repository examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_serverlessapplicationrepository_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Serverless Application Repository examples using AWS CLI."
relates_to:
---

# AWS Serverless Application Repository examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_serverlessapplicationrepository_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Serverless Application Repository examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with AWS Serverless Application Repository.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## put-application-policy

<a name="serverlessapplicationrepository_PutApplicationPolicy_cli_topic"></a>

The following code example shows how to use put-application-policy.

AWS CLI
Example 1: To share an application publicly
The following put-application-policy example shares an application publicly, so anyone can find and deploy your application in the AWS Serverless Application Repository.

```
aws serverlessrepo put-application-policy \
    --application-id {{arn:aws:serverlessrepo:us-west-2:123456789012:applications/my-test-application}} \
    --statements Principals='*',Actions=Deploy
```
Output:

```
{
    "Statements": [
        {
            "Actions": [
                "Deploy"
            ],
            "Principals": [
                ""
            ],
            "StatementId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        }
    ]
}
```
Example 2: To share an application privately
The following put-application-policy example shares an application privately, so only specific AWS accounts can find and deploy your application in the AWS Serverless Application Repository.

```
aws serverlessrepo put-application-policy \
    --application-id {{arn:aws:serverlessrepo:us-west-2:123456789012:applications/my-test-application}} \
    --statements {{Principals=123456789111,123456789222,Actions=Deploy}}
```
Output:

## put-application-policy (cont. 1)

```
{
    "Statements": [
        {
            "Actions": [
                "Deploy"
            ],
            "Principals": [
                "123456789111",
                "123456789222"
            ],
            "StatementId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        }
    ]
}
```
For more information, see [Sharing an Application Through the AWS CLI](https://docs.aws.amazon.com/serverlessrepo/latest/devguide/serverlessrepo-how-to-publish.html#share-application-cli) in the *AWS Serverless Application Repository Developer Guide*.
+  For API details, see [PutApplicationPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/serverlessrepo/put-application-policy.html) in *AWS CLI Command Reference*.
