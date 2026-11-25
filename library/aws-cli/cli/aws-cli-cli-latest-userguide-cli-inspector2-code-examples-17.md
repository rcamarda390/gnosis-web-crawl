---
title: "Amazon Inspector examples using AWS CLI: preview-agents"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Inspector examples using AWS CLI: preview-agents."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples-18.md
---

# Amazon Inspector examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Inspector examples using AWS CLI: preview-agents.

## preview-agents

<a name="inspector_PreviewAgents_cli_topic"></a>

The following code example shows how to use preview-agents.

AWS CLI
To preview agents
The following preview-agents example previews the agents installed on the EC2 instances that are part of the assessment target with the ARN of arn:aws:inspector:us-west-2:123456789012:target/0-0kFIPusq.

```
aws inspector preview-agents \
    --preview-agents-arn {{arn:aws:inspector:us-west-2:123456789012:target/0-0kFIPusq}}
```
Output:

```
{
    "agentPreviews": [
        {
            "agentId": "i-49113b93"
        }
    ]
}
```
+  For API details, see [PreviewAgents](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/preview-agents.html) in *AWS CLI Command Reference*.

## register-cross-account-access-role

<a name="inspector_RegisterCrossAccountAccessRole_cli_topic"></a>

The following code example shows how to use register-cross-account-access-role.

AWS CLI
To register the cross account access role
The following register-cross-account-access-role example registers the IAM role with the ARN of arn:aws:iam::123456789012:role/inspector that Amazon Inspector uses to list your EC2 instances at the start of the assessment run or when you call the preview-agents command.

```
aws inspector register-cross-account-access-role \
    --role-arn {{arn:aws:iam::123456789012:role/inspector}}
```
This command produces no output.
+  For API details, see [RegisterCrossAccountAccessRole](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/register-cross-account-access-role.html) in *AWS CLI Command Reference*.

## remove-attributes-from-findings

<a name="inspector_RemoveAttributesFromFindings_cli_topic"></a>

The following code example shows how to use remove-attributes-from-findings.

AWS CLI
To remove attributes from findings
The following remove-attributes-from-findings example removes the attribute with the key of Example and value of example from the finding with the ARN of arn:aws:inspector:us-west-2:123456789012:target/0-0kFIPusq/template/0-8l1VIE0D/run/0-Z02cjjug/finding/0-T8yM9mEU.

```
aws inspector remove-attributes-from-findings \
    --finding-arns {{arn:aws:inspector:us-west-2:123456789012:target/0-0kFIPusq/template/0-8l1VIE0D/run/0-Z02cjjug/finding/0-T8yM9mEU}} \
    --attribute-keys {{key=Example,value=example}}
```
Output:

```
{
    "failedItems": {}
}
```
+  For API details, see [RemoveAttributesFromFindings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/remove-attributes-from-findings.html) in *AWS CLI Command Reference*.

## set-tags-for-resource

<a name="inspector_SetTagsForResource_cli_topic"></a>

The following code example shows how to use set-tags-for-resource.

AWS CLI
To set tags for a resource
The following set-tags-for-resource example sets the tag with the key of Example and value of example to the assessment template with the ARN of arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-7sbz2Kz0.

```
aws inspector set-tags-for-resource \
    --resource-arn {{arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-7sbz2Kz0}} \
    --tags {{key=Example,value=example}}
```
This command produces no output.
+  For API details, see [SetTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/set-tags-for-resource.html) in *AWS CLI Command Reference*.
