---
title: "Amazon Inspector examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Inspector examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples-2.md
---

# Amazon Inspector examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Inspector examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon Inspector.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## add-attributes-to-findings

<a name="inspector_AddAttributesToFindings_cli_topic"></a>

The following code example shows how to use add-attributes-to-findings.

AWS CLI
To add attributes to findings
The following add-attributes-to-findings example assigns an attribute with the key of Example and value of example to the finding with the ARN of arn:aws:inspector:us-west-2:123456789012:target/0-0kFIPusq/template/0-8l1VIE0D/run/0-Z02cjjug/finding/0-T8yM9mEU.

```
aws inspector add-attributes-to-findings \
    --finding-arns {{arn:aws:inspector:us-west-2:123456789012:target/0-0kFIPusq/template/0-8l1VIE0D/run/0-Z02cjjug/finding/0-T8yM9mEU}} \
    --attributes {{key=Example,value=example}}
```
Output:

```
{
    "failedItems": {}
}
```
+  For API details, see [AddAttributesToFindings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/add-attributes-to-findings.html) in *AWS CLI Command Reference*.

## associate-member

<a name="inspector2_AssociateMember_cli_topic"></a>

The following code example shows how to use associate-member.

AWS CLI
To associate an AWS account with an Amazon Inspector delegated administrator
The following associate-member example associates an AWS account with an Amazon Inspector delegated administrator.

```
aws inspector2 associate-member \
    --account-id {{123456789012}}
```
Output:

```
{
    "accountId": "123456789012"
}
```
For more information, see [Managing multiple accounts in Amazon Inspector with AWS Organizations](https://docs.aws.amazon.com/inspector/latest/user/managing-multiple-accounts.html) in the *Amazon Inspector User Guide*.
+  For API details, see [AssociateMember](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector2/associate-member.html) in *AWS CLI Command Reference*.

## create-assessment-target

<a name="inspector_CreateAssessmentTarget_cli_topic"></a>

The following code example shows how to use create-assessment-target.

AWS CLI
To create an assessment target
The following create-assessment-target example creates an assessment target named ExampleAssessmentTarget using the resource group with the ARN of arn:aws:inspector:us-west-2:123456789012:resourcegroup/0-AB6DMKnv.

```
aws inspector create-assessment-target \
    --assessment-target-name {{ExampleAssessmentTarget}} \
    --resource-group-arn {{arn:aws:inspector:us-west-2:123456789012:resourcegroup/0-AB6DMKnv}}
```
Output:

```
{
    "assessmentTargetArn": "arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX"
}
```
+  For API details, see [CreateAssessmentTarget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/create-assessment-target.html) in *AWS CLI Command Reference*.
