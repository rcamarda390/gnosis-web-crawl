---
title: "IAM Access Analyzer examples using AWS CLI: validate-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_accessanalyzer_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM Access Analyzer examples using AWS CLI: validate-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-accessanalyzer-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-accessanalyzer-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-accessanalyzer-code-examples-15.md
---

# IAM Access Analyzer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_accessanalyzer_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM Access Analyzer examples using AWS CLI: validate-policy.

## validate-policy

<a name="accessanalyzer_ValidatePolicy_cli_topic"></a>

The following code example shows how to use validate-policy.

AWS CLI
To request the validation of a policy and returns a list of findings
The following validate-policy example requests the validation of a policy and returns a list of findings. The policy in the example is a role trust policy for an Amazon Cognito role used for web identity federation. The findings generated from the trust policy relate to an empty Sid element value and a mismatched policy principal due to the incorrect assume role action being used, sts:AssumeRole. The correct assume role action for use with Cognito is sts:AssumeRoleWithWebIdentity.

```
aws accessanalyzer validate-policy \
    --policy-document {{file://myfile.json}} \
    --policy-type {{RESOURCE_POLICY}}
```
Contents of myfile.json:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "",
            "Effect": "Allow",
            "Principal": {
                "Federated": "cognito-identity.amazonaws.com"
            },
            "Action": [
                "sts:AssumeRole",
                "sts:TagSession"
            ],
            "Condition": {
                "StringEquals": {
                    "cognito-identity.amazonaws.com:aud": "us-west-2_EXAMPLE"
                }
            }
        }
    ]
}
```
Output:
