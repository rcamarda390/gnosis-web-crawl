---
title: "Amazon Inspector examples using AWS CLI: update-assessment-target"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Inspector examples using AWS CLI: update-assessment-target."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples-18.md
---

# Amazon Inspector examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Inspector examples using AWS CLI: update-assessment-target.

## update-assessment-target

<a name="inspector_UpdateAssessmentTarget_cli_topic"></a>

The following code example shows how to use update-assessment-target.

AWS CLI
To update an assessment target
The following update-assessment-target example updates the assessment target with the ARN of arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX and the name of Example, and the resource group with the ARN of arn:aws:inspector:us-west-2:123456789012:resourcegroup/0-yNbgL5Pt.

```
aws inspector update-assessment-target \
    --assessment-target-arn {{arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX}} \
    --assessment-target-name {{Example}} \
    --resource-group-arn {{arn:aws:inspector:us-west-2:123456789012:resourcegroup/0-yNbgL5Pt}}
```
This command produces no output.
+  For API details, see [UpdateAssessmentTarget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/update-assessment-target.html) in *AWS CLI Command Reference*.

## update-filter

<a name="inspector2_UpdateFilter_cli_topic"></a>

The following code example shows how to use update-filter.

AWS CLI
To update a filter
The following update-filter example updates a filter to omit Lambda findings instead of ECR instance findings.

```
aws inspector2 update-filter \
    --filter-arn {{"arn:aws:inspector2:us-west-2:123456789012:owner/o-EXAMPLE222/filter/EXAMPLE444444444"}} \
    --name {{"ExampleSuppressionRuleLambda"}} \
    --description {{"This suppression rule omits Lambda instance findings"}} \
    --reason {{"Updating filter to omit Lambda instance findings instead of ECR instance findings"}}
```
Output:

```
{
    "arn": "arn:aws:inspector2:us-west-2:123456789012:owner/o-EXAMPLE222/filter/EXAMPLE444444444"
}
```
For more information, see [Managing findings in Amazon Inspector](https://docs.aws.amazon.com/inspector/latest/user/findings-managing.html) in the *Amazon Inspector User Guide*.
+  For API details, see [UpdateFilter](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector2/update-filter.html) in *AWS CLI Command Reference*.
