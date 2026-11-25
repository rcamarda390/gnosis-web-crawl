---
title: "AWS IoT Greengrass examples using AWS CLI: list-core-definition-versions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Greengrass examples using AWS CLI: list-core-definition-versions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples-31.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-greengrass-code-examples-33.md
---

# AWS IoT Greengrass examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_greengrass_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Greengrass examples using AWS CLI: list-core-definition-versions.

## list-core-definition-versions

<a name="greengrass_ListCoreDefinitionVersions_cli_topic"></a>

The following code example shows how to use list-core-definition-versions.

AWS CLI
To list the versions of a Greengrass core definition
The following list-core-definition-versions example lists all versions of the specified Greengrass core definition. You can use the list-core-definitions command to get the version ID.

```
aws greengrass list-core-definition-versions \
    --core-definition-id {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "Versions": [
        {
            "Arn": "arn:aws:greengrass:us-west-2:123456789012:/greengrass/definition/cores/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/versions/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "CreationTimestamp": "2019-06-18T16:14:17.709Z",
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Version": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
        }
    ]
}
```
For more information, see [Configure the AWS IoT Greengrass core](https://docs.aws.amazon.com/greengrass/v1/developerguide/gg-core.html) in the *AWS IoT Greengrass Developer Guide*.
+  For API details, see [ListCoreDefinitionVersions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/greengrass/list-core-definition-versions.html) in *AWS CLI Command Reference*.

## list-core-definitions

<a name="greengrass_ListCoreDefinitions_cli_topic"></a>

The following code example shows how to use list-core-definitions.

AWS CLI
To list Greengrass core definitions
The following list-core-definitions example lists all of the Greengrass core definitions for your AWS account.

```
aws greengrass list-core-definitions
```
Output:

## list-core-definitions (cont. 1)

```
{
    "Definitions": [
        {
            "Arn": "arn:aws:greengrass:us-west-2:123456789012:/greengrass/definition/cores/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "CreationTimestamp": "2018-10-17T04:30:32.786Z",
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "LastUpdatedTimestamp": "2018-10-17T04:30:32.786Z",
            "LatestVersion": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "LatestVersionArn": "arn:aws:greengrass:us-west-2:123456789012:/greengrass/definition/cores/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/versions/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
        },
        {
            "Arn": "arn:aws:greengrass:us-west-2:123456789012:/greengrass/definition/cores/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "CreationTimestamp": "2019-06-18T16:24:16.064Z",
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "LastUpdatedTimestamp": "2019-06-18T16:24:16.064Z",
            "LatestVersion": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "LatestVersionArn": "arn:aws:greengrass:us-west-2:123456789012:/greengrass/definition/cores/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333/versions/a1b2c3d4-5678-90ab-cdef-EXAMPLE44444"
        },
        {
            "Arn": "arn:aws:greengrass:us-west-2:123456789012:/greengrass/definition/cores/a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
            "CreationTimestamp": "2019-06-18T16:21:21.351Z",
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
            "LastUpdatedTimestamp": "2019-06-18T16:21:21.351Z",
            "LatestVersion": "a1b2c3d4-5678-90ab-cdef-EXAMPLE66666",
            "LatestVersionArn": "arn:aws:greengrass:us-west-2:123456789012:/greengrass/definition/cores/a1b2c3d4-5678-90ab-cdef-EXAMPLE55555/versions/a1b2c3d4-5678-90ab-cdef-EXAMPLE66666"
        },
        {
            "Arn": "arn:aws:greengrass:us-west-2:123456789012:/greengrass/definition/cores/a1b2c3d4-5678-90ab-cdef-EXAMPLE77777",
            "CreationTimestamp": "2019-06-18T16:14:17.709Z",
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE77777",
            "LastUpdatedTimestamp": "2019-06-18T16:14:17.709Z",
            "LatestVersion": "a1b2c3d4-5678-90ab-cdef-EXAMPLE88888",
            "LatestVersionArn": "arn:aws:greengrass:us-west-2:123456789012:/greengrass/definition/cores/a1b2c3d4-5678-90ab-cdef-EXAMPLE77777/versions/a1b2c3d4-5678-90ab-cdef-EXAMPLE88888"
        }
    ]
}
```
