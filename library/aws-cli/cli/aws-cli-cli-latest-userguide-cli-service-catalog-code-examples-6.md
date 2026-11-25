---
title: "Service Catalog examples using AWS CLI: delete-provisioning-artifact"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Service Catalog examples using AWS CLI: delete-provisioning-artifact."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-7.md
---

# Service Catalog examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Service Catalog examples using AWS CLI: delete-provisioning-artifact.

## delete-provisioning-artifact

<a name="service-catalog_DeleteProvisioningArtifact_cli_topic"></a>

The following code example shows how to use delete-provisioning-artifact.

AWS CLI
To delete a provisioning artifact
The following delete-provisioning-artifact example deletes the specified provisioning artifact.

```
aws servicecatalog delete-provisioning-artifact \
    --product-id {{prod-abc2uebuplcpw}} \
    --provisioning-artifact-id {{pa-pqabcddii7ouc}}
```
This command produces no output.
For more information, see [Managing Versions](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/managing-versions.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [DeleteProvisioningArtifact](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/delete-provisioning-artifact.html) in *AWS CLI Command Reference*.

## delete-tag-option

<a name="service-catalog_DeleteTagOption_cli_topic"></a>

The following code example shows how to use delete-tag-option.

AWS CLI
To delete a TagOption
The following delete-tag-option example deletes the specified TagOption.

```
aws servicecatalog delete-tag-option \
    --id {{tag-iabcdn4fzjjms}}
```
This command produces no output.
For more information, see [AWS Service Catalog TagOption Library](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/tagoptions.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [DeleteTagOption](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/delete-tag-option.html) in *AWS CLI Command Reference*.

## describe-constraint

<a name="service-catalog_DescribeConstraint_cli_topic"></a>

The following code example shows how to use describe-constraint.

AWS CLI
To describe a constraint
The following describe-constraint example describes a constraint.

```
aws servicecatalog describe-constraint \
    --id {{"cons-oqp52evr4bxxxx"}}
```
Output:

```
{
    "ConstraintDetail": {
        "ConstraintId": "cons-7tr6gei4bxxxx",
        "Type": "LAUNCH",
        "Owner": "123456789012",
        "ProductId": "prod-cfrfxmra3xxxx",
        "PortfolioId": "port-y3fnkeslpxxxx"
    },
    "ConstraintParameters": "{\"RoleArn\" : \"arn:aws:iam::123456789012:role/LaunchRole\"}",
    "Status": "AVAILABLE"
}
```
For more information, see [Using AWS Service Catalog Constraints](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/constraints.html) in the *AWS Service Catalog User Guide*.
+  For API details, see [DescribeConstraint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/describe-constraint.html) in *AWS CLI Command Reference*.

## describe-copy-product-status

<a name="service-catalog_DescribeCopyProductStatus_cli_topic"></a>

The following code example shows how to use describe-copy-product-status.

AWS CLI
To describe the status of the copy product operation
The following describe-copy-product-status example displays the current status of the specified asynchronous copy product operation.

```
aws servicecatalog describe-copy-product-status \
    --copy-product-token {{copyproduct-znn5tf5abcd3w}}
```
Output:

```
{
    "CopyProductStatus": "SUCCEEDED",
    "TargetProductId": "prod-os6hog7abcdt2"
}
```
For more information, see [Managing Products](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_products.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [DescribeCopyProductStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/describe-copy-product-status.html) in *AWS CLI Command Reference*.
