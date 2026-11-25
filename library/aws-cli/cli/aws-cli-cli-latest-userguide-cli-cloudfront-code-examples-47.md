---
title: "CloudFront examples using AWS CLI: update-distribution-tenant"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFront examples using AWS CLI: update-distribution-tenant."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-46.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-48.md
---

# CloudFront examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFront examples using AWS CLI: update-distribution-tenant.

## update-distribution-tenant

<a name="cloudfront_UpdateDistributionTenant_cli_topic"></a>

The following code example shows how to use update-distribution-tenant.

AWS CLI
To update a CloudFront distribution tenant
The following update-distribution-tenant example updates a CloudFront distribution tenant with a new parameter value and adds a country to the geo-restrictions.

```
aws cloudfront update-distribution-tenant \
    --cli-input-json {{file://update-tenant.json}}
```
Contents of update-tenant.json:

```
{
    "Id": "dt_2yMvQgam3QkJo2z54FDl91dk1AB",
    "IfMatch": "E1F83G8C2ARABC",
    "Parameters": [
        {
            "Name": "testParam",
            "Value": "newParameterValue"
        }
    ],
    "Customizations": {
        "WebAcl": {
            "Action": "disable"
        },
        "GeoRestrictions": {
            "RestrictionType": "whitelist",
            "Locations": [
                "DE",
                "GB",
                "ES"
            ]
        }
    }
}
```
Output:

## update-distribution-tenant (cont. 1)

```
{
    "ETag": "E1PA6795UKMABC",
    "DistributionTenant": {
        "Id": "dt_2yMvQgam3QkJo2z54FDl91dk1AB",
        "DistributionId": "E1XNX8R2GOAABC",
        "Name": "new-tenant-customizations",
        "Arn": "arn:aws:cloudfront::123456789012:distribution-tenant/dt_2yMvQgam3QkJo2z54FDl91dk1AB",
        "Domains": [
            {
                "Domain": "example.com",
                "Status": "active"
            }
        ],
        "Customizations": {
            "WebAcl": {
                "Action": "disable"
            },
            "GeoRestrictions": {
                "RestrictionType": "whitelist",
                "Locations": [
                    "DE",
                    "ES",
                    "GB"
                ]
            }
        },
        "Parameters": [
            {
                "Name": "testParam",
                "Value": "newParameterValue"
            }
        ],
        "ConnectionGroupId": "cg_2whCJoXMYCjHcxaLGrkllvyABC",
        "CreatedTime": "2025-06-11T15:54:02.142000+00:00",
        "LastModifiedTime": "2025-06-11T16:42:45.531000+00:00",
        "Enabled": false,
        "Status": "InProgress"
    }
}
```
For more information, see [Distribution tenant customizations](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/tenant-customization.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [UpdateDistributionTenant](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/update-distribution-tenant.html) in *AWS CLI Command Reference*.

## update-distribution

<a name="cloudfront_UpdateDistribution_cli_topic"></a>

The following code example shows how to use update-distribution.

AWS CLI
Example 1: To update a CloudFront distribution's default root object
The following update-distribution example updates the default root object to index.html for the CloudFront distribution with the ID EDFDVBD6EXAMPLE.

```
aws cloudfront update-distribution \
    --id {{EDFDVBD6EXAMPLE}} \
    --default-root-object {{index.html}}
```
Output:
