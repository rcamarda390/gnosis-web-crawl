---
title: "Creating, displaying, and deleting Amazon EC2 key pairs in the AWS CLI: Create a key pair (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-keypairs.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Creating, displaying, and deleting Amazon EC2 key pairs in the AWS CLI: Create a key pair (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-ec2-keypairs.md
---

# Creating, displaying, and deleting Amazon EC2 key pairs in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-keypairs.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Creating, displaying, and deleting Amazon EC2 key pairs in the AWS CLI: Create a key pair (cont. 2).

## Create a key pair (cont. 2)

If you're connecting to your instance from a Linux computer, we recommend that you use the following command to set the permissions of your private key file so that only you can read it.

```
$ chmod 400 {{MyKeyPair.pem}}
```

## Display your key pair

<a name="displaying-a-key-pair"></a>

A "fingerprint" is generated from your key pair, and you can use it to verify that the private key that you have on your local machine matches the public key that's stored in AWS.

The fingerprint is an SHA1 hash taken from a DER-encoded copy of the private key. This value is captured when the key pair is created, and is stored in AWS with the public key. You can view the fingerprint in the Amazon EC2 console or by running the AWS CLI command [aws ec2 describe-key-pairs](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-key-pairs.html).

The following example displays the fingerprint for MyKeyPair.

```
$ aws ec2 describe-key-pairs --key-name {{MyKeyPair}}
{
    "KeyPairs": [
        {
            "KeyName": "MyKeyPair",
            {{"KeyFingerprint": "1f:51:ae:28:bf:89:e9:d8:1f:25:5d:37:2d:7d:b8:ca:9f:f5:f1:6f"}}
        }
    ]
}
```

For more information about keys and fingerprints, see [Amazon EC2 Key Pairs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html) in the *Amazon EC2 User Guide*.

## Delete your key pair

<a name="deleting-a-key-pair"></a>

To delete a key pair, run the [aws ec2 delete-key-pair](https://docs.aws.amazon.com/cli/latest/reference/ec2/delete-key-pair.html) command, substituting {{MyKeyPair}} with the name of the pair to delete.

```
$ aws ec2 delete-key-pair --key-name {{MyKeyPair}}
```

## References

<a name="cli-services-ec2-keypairs-references"></a>

AWS CLI reference:
+ [aws ec2](https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html)
+ [aws ec2 create-key-pair](https://docs.aws.amazon.com/cli/latest/reference/ec2/create-key-pair.html)
+ [aws ec2 delete-key-pair](https://docs.aws.amazon.com/cli/latest/reference/ec2/delete-key-pair.html)
+ [aws ec2 describe-key-pairs](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-key-pairs.html)

Other reference:
+ [Amazon Elastic Compute Cloud Documentation](https://docs.aws.amazon.com/ec2/)
+ To view and contribute to AWS SDK and AWS CLI code examples, see the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/) on *GitHub*.
