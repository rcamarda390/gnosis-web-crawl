---
title: "Support examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_support_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Support examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-support-code-examples-2.md
---

# Support examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_support_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Support examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Support.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## add-attachments-to-set

<a name="support_AddAttachmentsToSet_cli_topic"></a>

The following code example shows how to use add-attachments-to-set.

AWS CLI
To add an attachment to a set
The following add-attachments-to-set example adds an image to a set that you can then specify for a support case in your AWS account. The data value is the base64-encoded contents of the image.

```
aws support add-attachments-to-set \
    --attachment-set-id {{"as-2f5a6faa2a4a1e600-mu-nk5xQlBr70-G1cUos5LZkd38KOAHZa9BMDVzNEXAMPLE"}} \
    --attachments {{fileName=troubleshoot-screenshot.png,data=iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==}}
```
Output:

```
{
    "attachmentSetId": "as-2f5a6faa2a4a1e600-mu-nk5xQlBr70-G1cUos5LZkd38KOAHZa9BMDVzNEXAMPLE",
    "expiryTime": "2020-05-14T17:04:40.790+0000"
}
```
For more information, see [Case management](https://docs.aws.amazon.com/awssupport/latest/user/case-management.html) in the *AWS Support User Guide*.
+  For API details, see [AddAttachmentsToSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/support/add-attachments-to-set.html) in *AWS CLI Command Reference*.

## add-communication-to-case

<a name="support_AddCommunicationToCase_cli_topic"></a>

The following code example shows how to use add-communication-to-case.

AWS CLI
To add communication to a case
The following add-communication-to-case example adds communications to a support case in your AWS account.

```
aws support add-communication-to-case \
    --case-id {{"case-12345678910-2013-c4c1d2bf33c5cf47"}} \
    --communication-body {{"I'm attaching a set of images to this case."}} \
    --cc-email-addresses {{"myemail@example.com"}} \
    --attachment-set-id {{"as-2f5a6faa2a4a1e600-mu-nk5xQlBr70-G1cUos5LZkd38KOAHZa9BMDVzNEXAMPLE"}}
```
Output:

```
{
    "result": true
}
```
For more information, see [Case management](https://docs.aws.amazon.com/awssupport/latest/user/case-management.html) in the *AWS Support User Guide*.
+  For API details, see [AddCommunicationToCase](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/support/add-communication-to-case.html) in *AWS CLI Command Reference*.

## create-case

<a name="support_CreateCase_cli_topic"></a>

The following code example shows how to use create-case.

AWS CLI
To create a case
The following create-case example creates a support case for your AWS account.

```
aws support create-case \
    --category-code {{"using-aws"}} \
    --cc-email-addresses {{"myemail@example.com"}} \
    --communication-body {{"I want to learn more about an AWS service."}} \
    --issue-type {{"technical"}} \
    --language {{"en"}} \
    --service-code {{"general-info"}} \
    --severity-code {{"low"}} \
    --subject {{"Question about my account"}}
```
Output:

```
{
    "caseId": "case-12345678910-2013-c4c1d2bf33c5cf47"
}
```
For more information, see [Case management](https://docs.aws.amazon.com/awssupport/latest/user/case-management.html) in the *AWS Support User Guide*.
+  For API details, see [CreateCase](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/support/create-case.html) in *AWS CLI Command Reference*.
