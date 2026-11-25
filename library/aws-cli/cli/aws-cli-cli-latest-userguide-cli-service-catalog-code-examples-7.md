---
title: "Service Catalog examples using AWS CLI: describe-portfolio-share-status"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Service Catalog examples using AWS CLI: describe-portfolio-share-status."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-service-catalog-code-examples-8.md
---

# Service Catalog examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_service-catalog_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Service Catalog examples using AWS CLI: describe-portfolio-share-status.

## describe-portfolio-share-status

<a name="service-catalog_DescribePortfolioShareStatus_cli_topic"></a>

The following code example shows how to use describe-portfolio-share-status.

AWS CLI
To describe portfolio share status
The following describe-portfolio-share-status example describes portfolio share status.

```
aws servicecatalog describe-portfolio-share-status \
    --portfolio-share-token {{"share-agngcybu4xxxx"}}
```
Output:

```
{
    "PortfolioShareToken": "share-agngcybu4xxxx",
    "PortfolioId": "port-y3fnkeslxxxxx",
    "OrganizationNodeValue": "123456789012",
    "Status": "COMPLETED",
    "ShareDetails": {
        "SuccessfulShares": [
            "123456789111"
        ],
        "ShareErrors": []
    }
}
```
For more information, see [Sharing a Portfolio](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios_sharing_how-to-share.html) in the *AWS Service Catalog User Guide*.
+  For API details, see [DescribePortfolioShareStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/describe-portfolio-share-status.html) in *AWS CLI Command Reference*.

## describe-portfolio-shares

<a name="service-catalog_DescribePortfolioShares_cli_topic"></a>

The following code example shows how to use describe-portfolio-shares.

AWS CLI
To describe portfolio shares
The following describe-portfolio-shares example describes portfolio shares.

```
aws servicecatalog describe-portfolio-shares \
    --portfolio-id {{port-y3fnkeslxxxxx}} \
    --type {{ACCOUNT}}
```
Output:

```
{
    "PortfolioShareDetails": [
        {
            "PrincipalId": "123456789012",
            "Type": "ACCOUNT",
            "Accepted": true,
            "ShareTagOptions": false,
            "SharePrincipals": false
        },
        {
            "PrincipalId": "123456789012",
            "Type": "ACCOUNT",
            "Accepted": false,
            "ShareTagOptions": false,
            "SharePrincipals": false
        }
    ]
}
```
For more information, see [Sharing a Portfolio](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios_sharing_how-to-share.html) in the *AWS Service Catalog User Guide*.
+  For API details, see [DescribePortfolioShares](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/describe-portfolio-shares.html) in *AWS CLI Command Reference*.

## describe-portfolio

<a name="service-catalog_DescribePortfolio_cli_topic"></a>

The following code example shows how to use describe-portfolio.

AWS CLI
To describe a portfolio
The following describe-portfolio example displays details for the specified portfolio.

```
aws servicecatalog describe-portfolio \
    --id {{port-2s6abcdq5wdh4}}
```
Output:

```
{
    "TagOptions": [],
    "PortfolioDetail": {
        "ARN": "arn:aws:catalog:us-west-2:123456789012:portfolio/port-2s6abcdq5wdh4",
        "Id": "port-2s6wuzyq5wdh4",
        "CreatedTime": 1571337221.555,
        "DisplayName": "my-portfolio",
        "ProviderName": "my-provider"
    },
    "Tags": []
}
```
For more information, see [Managing Portfolios](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/catalogs_portfolios.html) in the *AWS Service Catalog Administrator Guide*.
+  For API details, see [DescribePortfolio](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/servicecatalog/describe-portfolio.html) in *AWS CLI Command Reference*.

## describe-product-as-admin

<a name="service-catalog_DescribeProductAsAdmin_cli_topic"></a>

The following code example shows how to use describe-product-as-admin.

AWS CLI
To describe a product as an administrator
The following describe-product-as-admin example displays details for the specified product using administrator privileges.

```
aws servicecatalog describe-product-as-admin \
    --id {{prod-abcdcek6yhbxi}}
```
Output:
