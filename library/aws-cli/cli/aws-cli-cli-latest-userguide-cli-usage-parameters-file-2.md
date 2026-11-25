---
title: "Loading a parameter from a file in the AWS CLI: Binary files"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-file.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Loading a parameter from a file in the AWS CLI: Binary files."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-file.md
---

# Loading a parameter from a file in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-file.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Loading a parameter from a file in the AWS CLI: Binary files.

## Binary files

<a name="cli-usage-parameters-file-binary"></a>

For commands that take binary data as a parameter, specify that the data is binary content by using the fileb:// prefix. Commands that accept binary data include:
+  aws ec2 run-instances: --user-data parameter.
+  aws s3api put-object: --sse-customer-key parameter.
+  aws kms decrypt: --ciphertext-blob parameter.

The following example generates a binary 256-bit AES key using a Linux command line tool, and then provides it to Amazon S3 to encrypt an uploaded file server-side.

```
$ dd if=/dev/urandom bs=1 count=32 > sse.key
32+0 records in
32+0 records out
32 bytes (32 B) copied, 0.000164441 s, 195 kB/s
$ aws s3api put-object \
    --bucket amzn-s3-demo-bucket \
    --key test.txt \
    --body test.txt \
    {{--sse-customer-key fileb://sse.key}} \
    --sse-customer-algorithm AES256
{
    "SSECustomerKeyMD5": "iVg8oWa8sy714+FjtesrJg==",
    "SSECustomerAlgorithm": "AES256",
    "ETag": "\"a6118e84b76cf98bf04bbe14b6045c6c\""
}
```

For another example referencing a file containing JSON-formatted parameters, see [Attaching an IAM managed policy to a user](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-iam.md).

## Loading a file as a shorthand syntax value

<a name="cli-usage-parameters-file-shorthand"></a>

When using shorthand syntax where a value is large or complex, it is often easier to load in a file as a value. To load a file as a shorthand syntax value, the formatting will change slightly. Instead of key=value you'll use the @= operator instead of the = operator. The @= signifies to the AWS CLI that the value should be read as a file path and not a string. The following example shows a key-value pair loading a file for its value.

#### [ Linux or macOS ]

```
--option {{key@=file://template.txt}}
```

#### [ Windows ]

```
--option {{"key1@=file://template.txt"}}
```

The following example demonstrates loading a certificate file for the aws rolesanywhere create-trust-anchor command.

```
$ aws rolesanywhere create-trust-anchor --name TrustAnchor \
    --source sourceData={{{x509CertificateData@=file://root-ca.crt}}},sourceType="CERTIFICATE_BUNDLE"  \
    --enabled
```

For more information on shorthand syntax, see [Using shorthand syntax in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-shorthand.md).
