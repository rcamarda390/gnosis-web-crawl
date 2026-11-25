---
title: "IAM Access Analyzer examples using AWS CLI: check-no-new-access"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_accessanalyzer_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM Access Analyzer examples using AWS CLI: check-no-new-access."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-accessanalyzer-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-accessanalyzer-code-examples-3.md
---

# IAM Access Analyzer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_accessanalyzer_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM Access Analyzer examples using AWS CLI: check-no-new-access.

## check-no-new-access

<a name="accessanalyzer_CheckNoNewAccess_cli_topic"></a>

The following code example shows how to use check-no-new-access.

AWS CLI
To check whether new access is allowed for an updated policy when compared to the existing policy
The following check-no-new-access example checks whether new access is allowed for an updated policy when compared to the existing policy.

```
aws accessanalyzer check-no-new-access \
    --existing-policy-document {{file://existing-policy.json}} \
    --new-policy-document {{file://new-policy.json}} \
    --policy-type {{IDENTITY_POLICY}}
```
Contents of existing-policy.json:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:GetObject",
                "s3:ListBucket"
            ],
            "Resource": [
                "arn:aws:s3:::amzn-s3-demo-bucket",
                "arn:aws:s3:::amzn-s3-demo-bucket/*"
            ]
        }
    ]
}
```
Contents of new-policy.json:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:GetObject",
                "s3:GetObjectAcl",
                "s3:ListBucket"
            ],
            "Resource": [
                "arn:aws:s3:::amzn-s3-demo-bucket",
                "arn:aws:s3:::amzn-s3-demo-bucket/*"
            ]
        }
    ]
}
```
Output:

## check-no-new-access (cont. 1)

```
{
    "result": "FAIL",
    "message": "The modified permissions grant new access compared to your existing policy.",
    "reasons": [
        {
            "description": "New access in the statement with index: 0.",
            "statementIndex": 0
        }
    ]
}
```
For more information, see [Previewing access with IAM Access Analyzer APIs](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-preview-access-apis.html) in the *AWS IAM User Guide*.
+  For API details, see [CheckNoNewAccess](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/accessanalyzer/check-no-new-access.html) in *AWS CLI Command Reference*.

## check-no-public-access

<a name="accessanalyzer_CheckNoPublicAccess_cli_topic"></a>

The following code example shows how to use check-no-public-access.

AWS CLI
To check whether a resource policy can grant public access to the specified resource type
The following check-no-public-access example checks whether a resource policy can grant public access to the specified resource type.

```
aws accessanalyzer check-no-public-access \
    --policy-document {{file://check-no-public-access-myfile.json}} \
    --resource-type {{AWS::S3::Bucket}}
```
Contents of check-no-public-access-myfile.json:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "CheckNoPublicAccess",
            "Effect": "Allow",
            "Principal": { "AWS": "arn:aws:iam::123456789012:user/JohnDoe" },
            "Action": [
                "s3:GetObject"
            ]
        }
    ]
}
```
Output:

```
{
    "result": "PASS",
    "message": "The resource policy does not grant public access for the given resource type."
}
```
For more information, see [Previewing access with IAM Access Analyzer APIs](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-preview-access-apis.html) in the *AWS IAM User Guide*.
+  For API details, see [CheckNoPublicAccess](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/accessanalyzer/check-no-public-access.html) in *AWS CLI Command Reference*.
