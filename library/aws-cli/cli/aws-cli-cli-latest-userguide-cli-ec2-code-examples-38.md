---
title: "Amazon EC2 examples using AWS CLI: create-key-pair"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: create-key-pair."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-37.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-39.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: create-key-pair.

## create-key-pair

<a name="ec2_CreateKeyPair_cli_topic"></a>

The following code example shows how to use create-key-pair.

AWS CLI
To create a key pair
The following create-key-pair example creates a key pair named MyKeyPair.

```
aws ec2 create-key-pair \
    --key-name {{MyKeyPair}}
```
The output is an ASCII version of the private key and key fingerprint. You need to save the key to a file.
Output:

```
{
    "KeyFingerprint": "1f:51:ae:28:bf:89:e9:d8:1f:25:5d:37:2d:7d:b8:ca:9f:f5:f1:6f",
    "KeyMaterial": "-----BEGIN RSA PRIVATE KEY-----\nEXAMPLEKEYMATERIAL\n-----END RSA PRIVATE KEY-----",
    "KeyName": "MyKeyPair",
    "KeyPairId": "key-0b94643da6EXAMPLE"
}
```
For more information, see [Creating, displaying, and deleting Amazon EC2 key pairs in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-ec2-keypairs.md) in the *AWS Command Line Interface User Guide*.
+  For API details, see [CreateKeyPair](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-key-pair.html) in *AWS CLI Command Reference*.

## create-launch-template-version

<a name="ec2_CreateLaunchTemplateVersion_cli_topic"></a>

The following code example shows how to use create-launch-template-version.

AWS CLI
To create a launch template version
The following create-launch-template-version example creates a new launch template version based on version 1 of the launch template and specifies a different AMI ID.

```
aws ec2 create-launch-template-version \
    --launch-template-id {{lt-0abcd1234567890ab}} \
    --version-description {{WebVersion2}} \
    --source-version {{1}} \
    --launch-template-data '{{{"ImageId":"ami-c998b6b2"}}}'
```
Output:

```
{
    "LaunchTemplateVersion": {
        "VersionDescription": "WebVersion2",
        "LaunchTemplateId": "lt-0abcd1234567890ab",
        "LaunchTemplateName": "WebServers",
        "VersionNumber": 2,
        "CreatedBy": "arn:aws:iam::123456789012:root",
        "LaunchTemplateData": {
            "ImageId": "ami-c998b6b2",
            "InstanceType": "t2.micro",
            "NetworkInterfaces": [
                {
                    "Ipv6Addresses": [
                        {
                            "Ipv6Address": "2001:db8:1234:1a00::123"
                        }
                    ],
                    "DeviceIndex": 0,
                    "SubnetId": "subnet-7b16de0c",
                    "AssociatePublicIpAddress": true
                }
            ]
        },
        "DefaultVersion": false,
        "CreateTime": "2017-12-01T13:35:46.000Z"
    }
}
```
For more information, see [Modify a launch template (manage launch template versions)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-launch-template-versions.html) in the *Amazon EC2 User Guide*.
+  For API details, see [CreateLaunchTemplateVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/create-launch-template-version.html) in *AWS CLI Command Reference*.

## create-launch-template

<a name="ec2_CreateLaunchTemplate_cli_topic"></a>

The following code example shows how to use create-launch-template.

AWS CLI
Example 1: To create a launch template
The following create-launch-template example creates a launch template that specifies the subnet in which to launch the instance , assigns a public IP address and an IPv6 address to the instance, and creates a tag for the instance.

```
aws ec2 create-launch-template \
    --launch-template-name {{TemplateForWebServer}} \
    --version-description {{WebVersion1}} \
    --launch-template-data '{{{"NetworkInterfaces":[{"AssociatePublicIpAddress":true,"DeviceIndex":0,"Ipv6AddressCount":1,"SubnetId":"subnet-7b16de0c"}],"ImageId":"ami-8c1be5f6","InstanceType":"t2.small","TagSpecifications":[{"ResourceType":"instance","Tags":[{"Key":"purpose","Value":"webserver"}]}]}}}'
```
Output:
