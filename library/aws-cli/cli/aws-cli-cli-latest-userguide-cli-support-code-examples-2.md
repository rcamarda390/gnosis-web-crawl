---
title: "Support examples using AWS CLI: describe-attachment"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_support_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Support examples using AWS CLI: describe-attachment."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-support-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-support-code-examples-3.md
---

# Support examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_support_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Support examples using AWS CLI: describe-attachment.

## describe-attachment

<a name="support_DescribeAttachment_cli_topic"></a>

The following code example shows how to use describe-attachment.

AWS CLI
To describe an attachment
The following describe-attachment example returns information about the attachment with the specified ID.

```
aws support describe-attachment \
    --attachment-id {{"attachment-KBnjRNrePd9D6Jx0-Mm00xZuDEaL2JAj_0-gJv9qqDooTipsz3V1Nb19rCfkZneeQeDPgp8X1iVJyHH7UuhZDdNeqGoduZsPrAhyMakqlc60-iJjL5HqyYGiT1FG8EXAMPLE"}}
```
Output:

```
{
    "attachment": {
        "fileName": "troubleshoot-screenshot.png",
        "data": "base64-blob"
    }
}
```
For more information, see [Case management](https://docs.aws.amazon.com/awssupport/latest/user/case-management.html) in the *AWS Support User Guide*.
+  For API details, see [DescribeAttachment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/support/describe-attachment.html) in *AWS CLI Command Reference*.

## describe-cases

<a name="support_DescribeCases_cli_topic"></a>

The following code example shows how to use describe-cases.

AWS CLI
To describe a case
The following describe-cases example returns information about the specified support case in your AWS account.

```
aws support describe-cases \
    --display-id {{"1234567890"}} \
    --after-time {{"2020-03-23T21:31:47.774Z"}} \
    --include-resolved-cases \
    --language {{"en"}} \
    --no-include-communications \
    --max-items {{1}}
```
Output:

```
{
    "cases": [
        {
            "status": "resolved",
            "ccEmailAddresses": [],
            "timeCreated": "2020-03-23T21:31:47.774Z",
            "caseId": "case-12345678910-2013-c4c1d2bf33c5cf47",
            "severityCode": "low",
            "language": "en",
            "categoryCode": "using-aws",
            "serviceCode": "general-info",
            "submittedBy": "myemail@example.com",
            "displayId": "1234567890",
            "subject": "Question about my account"
        }
    ]
}
```
For more information, see [Case management](https://docs.aws.amazon.com/awssupport/latest/user/case-management.html) in the *AWS Support User Guide*.
+  For API details, see [DescribeCases](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/support/describe-cases.html) in *AWS CLI Command Reference*.

## describe-communications

<a name="support_DescribeCommunications_cli_topic"></a>

The following code example shows how to use describe-communications.

AWS CLI
To describe the latest communication for a case
The following describe-communications example returns the latest communication for the specified support case in your AWS account.

```
aws support describe-communications \
    --case-id {{"case-12345678910-2013-c4c1d2bf33c5cf47"}} \
    --after-time {{"2020-03-23T21:31:47.774Z"}} \
    --max-items {{1}}
```
Output:

```
{
    "communications": [
        {
            "body": "I want to learn more about an AWS service.",
            "attachmentSet": [],
            "caseId": "case-12345678910-2013-c4c1d2bf33c5cf47",
            "timeCreated": "2020-05-12T23:12:35.000Z",
            "submittedBy": "Amazon Web Services"
        }
    ],
    "NextToken": "eyJuZXh0VG9rZW4iOiBudWxsLCAiYm90b190cnVuY2F0ZV9hbW91bnQEXAMPLE=="
}
```
For more information, see [Case management](https://docs.aws.amazon.com/awssupport/latest/user/case-management.html) in the *AWS Support User Guide*.
+  For API details, see [DescribeCommunications](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/support/describe-communications.html) in *AWS CLI Command Reference*.
