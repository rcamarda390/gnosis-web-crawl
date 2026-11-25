---
title: "CloudFront examples using AWS CLI: list-distributions (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFront examples using AWS CLI: list-distributions (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-38.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-40.md
---

# CloudFront examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFront examples using AWS CLI: list-distributions (cont. 2).

## list-distributions (cont. 2)

For more information, see [Configure distributions](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-working-with.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [ListDistributions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/list-distributions.html) in *AWS CLI Command Reference*.

## list-domain-conflicts

<a name="cloudfront_ListDomainConflicts_cli_topic"></a>

The following code example shows how to use list-domain-conflicts.

AWS CLI
To list domain conflicts for a CloudFront distribution
The following list-domain-conflicts example lists domain conflicts for a CloudFront distribution.

```
aws cloudfront list-domain-conflicts \
    --domain {{example.com}} \
    --domain-control-validation-resource {{"DistributionTenantId=dt_2x9GhoK0TZRsohWzv1b9It8J1AB"}}
```
Output:

```
{
    "DomainConflicts": [
        {
            "Domain": "example.com",
            "ResourceType": "distribution-tenant",
            "ResourceId": "***************ohWzv1b9It8J1AB",
            "AccountId": "123456789012"
        }
    ]
}
```
For more information, see [Move an alternate domain name to a different distribution](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/alternate-domain-names-move.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [ListDomainConflicts](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/list-domain-conflicts.html) in *AWS CLI Command Reference*.

## list-field-level-encryption-configs

<a name="cloudfront_ListFieldLevelEncryptionConfigs_cli_topic"></a>

The following code example shows how to use list-field-level-encryption-configs.

AWS CLI
To list CloudFront field-level encryption configurations
The following list-field-level-encryption-configs example gets a list of the CloudFront field-level encryption configurations in your AWS account.

```
aws cloudfront list-field-level-encryption-configs
```
Output:

## list-field-level-encryption-configs (cont. 1)

```
{
    "FieldLevelEncryptionList": {
        "MaxItems": 100,
        "Quantity": 1,
        "Items": [
            {
                "Id": "C3KM2WVD605UAY",
                "LastModifiedTime": "2019-12-10T21:30:18.974Z",
                "Comment": "Example FLE configuration",
                "QueryArgProfileConfig": {
                    "ForwardWhenQueryArgProfileIsUnknown": true,
                    "QueryArgProfiles": {
                        "Quantity": 0,
                        "Items": []
                    }
                },
                "ContentTypeProfileConfig": {
                    "ForwardWhenContentTypeIsUnknown": true,
                    "ContentTypeProfiles": {
                        "Quantity": 1,
                        "Items": [
                            {
                                "Format": "URLEncoded",
                                "ProfileId": "P280MFCLSYOCVU",
                                "ContentType": "application/x-www-form-urlencoded"
                            }
                        ]
                    }
                }
            }
        ]
    }
}
```
For more information, see [Use field-level encryption to help protect sensitive data](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/field-level-encryption.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [ListFieldLevelEncryptionConfigs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/list-field-level-encryption-configs.html) in *AWS CLI Command Reference*.

## list-field-level-encryption-profiles

<a name="cloudfront_ListFieldLevelEncryptionProfiles_cli_topic"></a>

The following code example shows how to use list-field-level-encryption-profiles.

AWS CLI
To list CloudFront field-level encryption profiles
The following list-field-level-encryption-profiles example gets a list of the CloudFront field-level encryption profiles in your AWS account.

```
aws cloudfront list-field-level-encryption-profiles
```
Output:
