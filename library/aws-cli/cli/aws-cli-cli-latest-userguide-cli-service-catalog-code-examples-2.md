---
title: "Service Catalog examples using AWS CLI: associate-tag-option-with-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Service Catalog examples using AWS CLI: associate-tag-option-with-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-3.md
---

# Service Catalog examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Service Catalog examples using AWS CLI: associate-tag-option-with-resource.

## associate-tag-option-with-resource

<a name="service-catalog_AssociateTagOptionWithResource_cli_topic"></a>

The following code example shows how to use associate-tag-option-with-resource.

AWS CLI
To associate a TagOption with a resource
The following associate-tag-option-with-resource example associates the specified TagOption with the specified resource.

```
aws servicecatalog associate-tag-option-with-resource \
    --resource-id {{port-2s6abcdq5wdh4}} \
    --tag-option-id {{tag-p3abc2pkpz5qc}}
```
This command produces no output.
For more information, see [AWS Service Catalog TagOption Library](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/tagoptions.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [AssociateTagOptionWithResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/associate-tag-option-with-resource.html) in *AWS CLI Command Reference*.

## copy-product

<a name="service-catalog_CopyProduct_cli_topic"></a>

The following code example shows how to use copy-product.

AWS CLI
To copy a product
The following copy-product example makes a copy of the specified product, using a JSON file to pass parameters.

```
aws servicecatalog copy-product \
    --cli-input-json {{file://copy-product-input.json}}
```
Contents of copy-product-input.json:

```
{
    "SourceProductArn": "arn:aws:catalog:us-west-2:123456789012:product/prod-tcabcd3syn2xy",
    "TargetProductName": "copy-of-myproduct",
    "CopyOptions": [
        "CopyTags"
    ]
}
```
Output:

```
{
    "CopyProductToken": "copyproduct-abc5defgjkdji"
}
```
For more information, see [Managing Products](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_products.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [CopyProduct](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/copy-product.html) in *AWS CLI Command Reference*.

## create-constraint

<a name="service-catalog_CreateConstraint_cli_topic"></a>

The following code example shows how to use create-constraint.

AWS CLI
To create a constraints
The following create-constraint example creates a constraint.

```
aws servicecatalog create-constraint \
    --portfolio-id {{port-y3fnkesxxxxx}} \
    --product-id {{prod-cfrfxmraxxxxx}} \
    --type {{LAUNCH}} \
    --parameters '{{{"RoleArn" : "arn:aws:iam::123456789012:role/LaunchRole"}}}'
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
    "Status": "CREATING"
}
```
For more information, see [Using AWS Service Catalog Constraints](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/constraints.html) in the *AWS Service Catalog User Guide*.
+  For API details, see [CreateConstraint](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/create-constraint.html) in *AWS CLI Command Reference*.

## create-portfolio-share

<a name="service-catalog_CreatePortfolioShare_cli_topic"></a>

The following code example shows how to use create-portfolio-share.

AWS CLI
To share a portfolio with an account
The following create-portfolio-share example shares the specified portfolio with the specified account.

```
aws servicecatalog create-portfolio-share \
    --portfolio-id {{port-2s6abcdef5wdh4}} \
    --account-id {{123456789012}}
```
This command produces no output.
For more information, see [Sharing a Portfolio](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios_sharing_how-to-share.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [CreatePortfolioShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/create-portfolio-share.html) in *AWS CLI Command Reference*.
