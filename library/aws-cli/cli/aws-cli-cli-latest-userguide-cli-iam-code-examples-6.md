---
title: "IAM examples using AWS CLI: create-policy-version"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: create-policy-version."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-7.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: create-policy-version.

## create-policy-version

<a name="iam_CreatePolicyVersion_cli_topic"></a>

The following code example shows how to use create-policy-version.

AWS CLI
To create a new version of a managed policy
The following create-policy-version example creates a new v2 version of the IAM policy whose ARN is arn:aws:iam::123456789012:policy/MyPolicy and makes it the default version.

```
aws iam create-policy-version \
    --policy-arn {{arn:aws:iam::123456789012:policy/MyPolicy}} \
    --policy-document {{file://NewPolicyVersion.json}} \
    --set-as-default
```
Contents of NewPolicyVersion.json:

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
Output:

```
{
    "PolicyVersion": {
        "CreateDate": "2015-06-16T18:56:03.721Z",
        "VersionId": "v2",
        "IsDefaultVersion": true
    }
}
```
For more information, see [Versioning IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-versioning.html) in the *AWS IAM User Guide*.
+  For API details, see [CreatePolicyVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/create-policy-version.html) in *AWS CLI Command Reference*.

## create-policy

<a name="iam_CreatePolicy_cli_topic"></a>

The following code example shows how to use create-policy.

AWS CLI
Example 1: To create a customer managed policy
The following create-policy example creates a customer managed policy named my-policy. The file policy.json is a JSON document in the current folder that grants read only access to the shared folder in an Amazon S3 bucket named amzn-s3-demo-bucket.

```
aws iam create-policy \
    --policy-name {{my-policy}} \
    --policy-document {{file://policy.json}}
```
Contents of policy.json:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:Get*",
                "s3:List*"
            ],
            "Resource": [
                "arn:aws:s3:::amzn-s3-demo-bucket/shared/*"
            ]
        }
    ]
}
```
Output:

```
{
    "Policy": {
        "PolicyName": "my-policy",
        "CreateDate": "2015-06-01T19:31:18.620Z",
        "AttachmentCount": 0,
        "IsAttachable": true,
        "PolicyId": "ZXR6A36LTYANPAI7NJ5UV",
        "DefaultVersionId": "v1",
        "Path": "/",
        "Arn": "arn:aws:iam::0123456789012:policy/my-policy",
        "UpdateDate": "2015-06-01T19:31:18.620Z"
    }
}
```
For more information on using files as input for string parameters, see [Specify parameter values for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters.md) in the *AWS CLI User Guide*.
Example 2: To create a customer managed policy with a description
The following create-policy example creates a customer managed policy named my-policy with an immutable description.
The file policy.json is a JSON document in the current folder that grants access to all Put, List, and Get actions for an Amazon S3 bucket named amzn-s3-demo-bucket.
