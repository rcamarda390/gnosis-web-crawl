---
title: "Using shorthand syntax in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-shorthand.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using shorthand syntax in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-shorthand-2.md
---

# Using shorthand syntax in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-shorthand.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using shorthand syntax in the AWS CLI.

The AWS Command Line Interface (AWS CLI) can accept many of its option parameters in JSON format. However, it can be tedious to enter large JSON lists or structures on the command line. To make this easier, the AWS CLI also supports a shorthand syntax that enables a simpler representation of your option parameters than using the full JSON format.

Topics
+ Structure parameters with key-value pairs
+ Loading a file as a shorthand syntax value
+ Using shorthand syntax with the AWS CLI

## Structure parameters with key-value pairs

<a name="shorthand-structure-parameters"></a>

The shorthand syntax in the AWS CLI makes it easier for users to input parameters that are flat (non-nested structures). The format is a comma-separated list of key-value pairs. Be sure to use the [quoting](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings.md) and escaping rules appropriate for your terminal as shorthand syntax are strings.

#### [ Linux or macOS ]

```
--option {{key1=value1,key2=value2,key3=value3}}
```

Is equivalent to the following example, formatted in JSON.

```
--option {{'{"key1":"value1","key2":"value2","key3":"value3"}'}}
```

#### [ Windows ]

```
--option {{"key1=value1,key2=value2,key3=value3"}}
```

Is equivalent to the following example, formatted in JSON.

```
--option {{'{"key1":"value1","key2":"value2","key3":"value3"}'}}
```

There must be no white space between each comma-separated key-value pair. Here is an example of the Amazon DynamoDB update-table command with the --provisioned-throughput option specified in shorthand.

```
$ aws dynamodb update-table \
    --provisioned-throughput {{ReadCapacityUnits=15,WriteCapacityUnits=10}} \
    --table-name MyDDBTable
```

This is equivalent to the following example formatted in JSON.

```
$ aws dynamodb update-table \
    --provisioned-throughput {{'{"ReadCapacityUnits":15,"WriteCapacityUnits":10}'}} \
    --table-name MyDDBTable
```

## Loading a file as a shorthand syntax value

<a name="shorthand-files"></a>

When a value is large or complex, it is often easier to load in as a value. To load a file as a shorthand syntax value, the formatting will change slightly. Instead of key=value you'll use the @= operator instead of the = operator. The @= signifies to the AWS CLI that the value should be read as a file path and not a string. When loading files in shorthand syntax, the usual [AWS CLI file formatting rules apply](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-file.md). The following example shows a key-value pair loading a file for its value.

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
