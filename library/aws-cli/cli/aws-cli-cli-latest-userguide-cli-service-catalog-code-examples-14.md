---
title: "Service Catalog examples using AWS CLI: list-portfolios"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Service Catalog examples using AWS CLI: list-portfolios."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-15.md
---

# Service Catalog examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Service Catalog examples using AWS CLI: list-portfolios.

## list-portfolios

<a name="service-catalog_ListPortfolios_cli_topic"></a>

The following code example shows how to use list-portfolios.

AWS CLI
To list portfolios
The following list-portfolios example lists the Service Catalog portfolios in the current Region.

```
aws servicecatalog list-portfolios
```
Output:

```
{
    "PortfolioDetails": [
        {
            "CreatedTime": 1559665256.348,
            "ARN": "arn:aws:catalog:us-west-2:123456789012:portfolio/port-5pzcxmplst4ei",
            "DisplayName": "my-portfolio",
            "Id": "port-5pzcxmplst4ei",
            "ProviderName": "my-user"
        }
    ]
}
```
For more information, see [Managing Portfolios](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [ListPortfolios](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/list-portfolios.html) in *AWS CLI Command Reference*.

## list-principals-for-portfolio

<a name="service-catalog_ListPrincipalsForPortfolio_cli_topic"></a>

The following code example shows how to use list-principals-for-portfolio.

AWS CLI
To list all principals for a portfolio
The following list-principals-for-portfolio example lists all principals for the specified portfolio.

```
aws servicecatalog list-principals-for-portfolio \
    --portfolio-id {{port-2s6abcdq5wdh4}}
```
Output:

```
{
    "Principals": [
        {
            "PrincipalARN": "arn:aws:iam::123456789012:user/usertest",
            "PrincipalType": "IAM"
        }
    ]
}
```
For more information, see [Granting Access to Users](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios_users.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [ListPrincipalsForPortfolio](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/list-principals-for-portfolio.html) in *AWS CLI Command Reference*.

## list-provisioning-artifacts

<a name="service-catalog_ListProvisioningArtifacts_cli_topic"></a>

The following code example shows how to use list-provisioning-artifacts.

AWS CLI
To list all provisioning artifacts for a product
The following list-provisioning-artifacts example lists all provisioning artifacts for the specified product.

```
aws servicecatalog list-provisioning-artifacts \
    --product-id {{prod-nfi2abcdefgcpw}}
```
Output:

```
{
    "ProvisioningArtifactDetails": [
        {
            "Id": "pa-abcdef54ipm6z",
            "Description": "test-version-description",
            "Type": "CLOUD_FORMATION_TEMPLATE",
            "CreatedTime": 1576021147.0,
            "Active": true,
            "Name": "test-version-name"
        },
        {
            "Id": "pa-bb4zyxwwnaio",
            "Description": "test description",
            "Type": "CLOUD_FORMATION_TEMPLATE",
            "CreatedTime": 1576022545.0,
            "Active": true,
            "Name": "test-provisioning-artifact-2"
        }
    ]
}
```
For more information, see [Managing Versions](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/managing-versions.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [ListProvisioningArtifacts](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/list-provisioning-artifacts.html) in *AWS CLI Command Reference*.
