---
title: "CloudFront examples using AWS CLI: get-field-level-encryption-config"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFront examples using AWS CLI: get-field-level-encryption-config."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-27.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-29.md
---

# CloudFront examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFront examples using AWS CLI: get-field-level-encryption-config.

## get-field-level-encryption-config

<a name="cloudfront_GetFieldLevelEncryptionConfig_cli_topic"></a>

The following code example shows how to use get-field-level-encryption-config.

AWS CLI
To get metadata about a CloudFront field-level encryption configuration
The following get-field-level-encryption-config example gets metadata about the CloudFront field-level encryption configuration with the ID C3KM2WVD605UAY, including its ETag.

```
aws cloudfront get-field-level-encryption-config \
    --id {{C3KM2WVD605UAY}}
```
Output:

```
{
    "ETag": "E2P4Z4VU7TY5SG",
    "FieldLevelEncryptionConfig": {
        "CallerReference": "cli-example",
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
}
```
For more information, see [Use field-level encryption to help protect sensitive data](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/field-level-encryption.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [GetFieldLevelEncryptionConfig](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/get-field-level-encryption-config.html) in *AWS CLI Command Reference*.

## get-field-level-encryption-profile-config

<a name="cloudfront_GetFieldLevelEncryptionProfileConfig_cli_topic"></a>

The following code example shows how to use get-field-level-encryption-profile-config.

AWS CLI
To get a CloudFront field-level encryption profile configuration
The following get-field-level-encryption-profile-config example gets metadata about the CloudFront field-level encryption profile with ID PPK0UOSIF5WSV, including its ETag.

```
aws cloudfront get-field-level-encryption-profile-config \
    --id {{PPK0UOSIF5WSV}}
```
Output:

```
{
    "ETag": "E1QQG65FS2L2GC",
    "FieldLevelEncryptionProfileConfig": {
        "Name": "ExampleFLEProfile",
        "CallerReference": "cli-example",
        "Comment": "FLE profile for AWS CLI example",
        "EncryptionEntities": {
            "Quantity": 1,
            "Items": [
                {
                    "PublicKeyId": "K2K8NC4HVFE3M0",
                    "ProviderId": "ExampleFLEProvider",
                    "FieldPatterns": {
                        "Quantity": 1,
                        "Items": [
                            "ExampleSensitiveField"
                        ]
                    }
                }
            ]
        }
    }
}
```
For more information, see [Use field-level encryption to help protect sensitive data](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/field-level-encryption.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [GetFieldLevelEncryptionProfileConfig](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/get-field-level-encryption-profile-config.html) in *AWS CLI Command Reference*.
