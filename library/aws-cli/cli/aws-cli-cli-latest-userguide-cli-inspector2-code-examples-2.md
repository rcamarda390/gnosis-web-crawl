---
title: "Amazon Inspector examples using AWS CLI: create-assessment-template"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Inspector examples using AWS CLI: create-assessment-template."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples-3.md
---

# Amazon Inspector examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Inspector examples using AWS CLI: create-assessment-template.

## create-assessment-template

<a name="inspector_CreateAssessmentTemplate_cli_topic"></a>

The following code example shows how to use create-assessment-template.

AWS CLI
To create an assessment template
The following create-assessment-template example creates an assessment template called ExampleAssessmentTemplate for the assessment target with the ARN of arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX.

```
aws inspector create-assessment-template \
    --assessment-target-arn {{arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX}} \
    --assessment-template-name {{ExampleAssessmentTemplate}} \
    --duration-in-seconds {{180}} \
    --rules-package-arns {{arn:aws:inspector:us-west-2:758058086616:rulespackage/0-9hgA516p}} \
    --user-attributes-for-findings {{key=ExampleTag,value=examplevalue}}
```
Output:

```
{
    "assessmentTemplateArn": "arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-it5r2S4T"
}
```
+  For API details, see [CreateAssessmentTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/create-assessment-template.html) in *AWS CLI Command Reference*.

## create-filter

<a name="inspector2_CreateFilter_cli_topic"></a>

The following code example shows how to use create-filter.

AWS CLI
To create a filter
The following create-filter example creates a suppression rule that omits ECR instance type findings.

```
aws inspector2 create-filter \
    --name {{"ExampleSuppressionRuleECR"}} \
    --description {{"This suppression rule omits ECR instance type findings"}} \
    --action {{SUPPRESS}} \
    --filter-criteria '{{resourceType=[{comparison="EQUALS", value="AWS_ECR_INSTANCE"}]}}'
```
Output:

```
{
    "arn": "arn:aws:inspector2:us-west-2:123456789012:owner/o-EXAMPLE222/filter/EXAMPLE444444444"
}
```
For more information, see [Filtering Amazon Inspector findings](https://docs.aws.amazon.com/inspector/latest/user/findings-managing-filtering.html) in the *Amazon Inspector User Guide*.
+  For API details, see [CreateFilter](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector2/create-filter.html) in *AWS CLI Command Reference*.

## create-findings-report

<a name="inspector2_CreateFindingsReport_cli_topic"></a>

The following code example shows how to use create-findings-report.

AWS CLI
To create a findings report
The following create-findings-report example creates a finding report.

```
aws inspector2 create-findings-report \
    --report-format {{CSV}} \
    --s3-destination {{bucketName=inspector-sbom-123456789012,keyPrefix=sbom-key,kmsKeyArn=arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --filter-criteria '{{{"ecrImageRepositoryName":[{"comparison":"EQUALS","value":"debian"}]}}}'
```
Output:

```
{
    "reportId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
}
```
For more information, see [Managing findings in Amazon Inspector](https://docs.aws.amazon.com/inspector/latest/user/findings-managing.html) in the *Amazon Inspector User Guide*.
+  For API details, see [CreateFindingsReport](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector2/create-findings-report.html) in *AWS CLI Command Reference*.

## create-resource-group

<a name="inspector_CreateResourceGroup_cli_topic"></a>

The following code example shows how to use create-resource-group.

AWS CLI
To create a resource group
The following create-resource-group example creates a resource group using the tag key of Name and value of example.

```
aws inspector create-resource-group \
    --resource-group-tags {{key=Name,value=example}}
```
Output:

```
{
    "resourceGroupArn": "arn:aws:inspector:us-west-2:123456789012:resourcegroup/0-AB6DMKnv"
}
```
+  For API details, see [CreateResourceGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/create-resource-group.html) in *AWS CLI Command Reference*.
