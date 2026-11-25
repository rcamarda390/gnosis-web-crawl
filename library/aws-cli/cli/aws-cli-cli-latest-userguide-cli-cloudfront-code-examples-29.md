---
title: "CloudFront examples using AWS CLI: get-field-level-encryption-profile"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudFront examples using AWS CLI: get-field-level-encryption-profile."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-28.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloudfront-code-examples-30.md
---

# CloudFront examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloudfront_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudFront examples using AWS CLI: get-field-level-encryption-profile.

## get-field-level-encryption-profile

<a name="cloudfront_GetFieldLevelEncryptionProfile_cli_topic"></a>

The following code example shows how to use get-field-level-encryption-profile.

AWS CLI
To get a CloudFront field-level encryption profile
The following get-field-level-encryption-profile example gets the CloudFront field-level encryption profile with ID PPK0UOSIF5WSV, including its ETag.

```
aws cloudfront get-field-level-encryption-profile \
    --id {{PPK0UOSIF5WSV}}
```
Output:

```
{
    "ETag": "E1QQG65FS2L2GC",
    "FieldLevelEncryptionProfile": {
        "Id": "PPK0UOSIF5WSV",
        "LastModifiedTime": "2019-12-10T01:03:16.537Z",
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
}
```
For more information, see [Use field-level encryption to help protect sensitive data](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/field-level-encryption.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [GetFieldLevelEncryptionProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/get-field-level-encryption-profile.html) in *AWS CLI Command Reference*.

## get-field-level-encryption

<a name="cloudfront_GetFieldLevelEncryption_cli_topic"></a>

The following code example shows how to use get-field-level-encryption.

AWS CLI
To get a CloudFront field-level encryption configuration
The following get-field-level-encryption example gets the CloudFront field-level encryption configuration with the ID C3KM2WVD605UAY, including its ETag.

```
aws cloudfront get-field-level-encryption \
    --id {{C3KM2WVD605UAY}}
```
Output:

```
{
    "ETag": "E2P4Z4VU7TY5SG",
    "FieldLevelEncryption": {
        "Id": "C3KM2WVD605UAY",
        "LastModifiedTime": "2019-12-10T21:30:18.974Z",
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
}
```
For more information, see [Use field-level encryption to help protect sensitive data](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/field-level-encryption.html) in the *Amazon CloudFront Developer Guide*.
+  For API details, see [GetFieldLevelEncryption](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloudfront/get-field-level-encryption.html) in *AWS CLI Command Reference*.
