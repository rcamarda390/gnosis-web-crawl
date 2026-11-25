---
title: "Amazon MSK examples using AWS CLI: update-cluster-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kafka_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon MSK examples using AWS CLI: update-cluster-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kafka-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kafka-code-examples-3.md
---

# Amazon MSK examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kafka_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon MSK examples using AWS CLI: update-cluster-configuration.

## update-cluster-configuration

<a name="kafka_UpdateClusterConfiguration_cli_topic"></a>

The following code example shows how to use update-cluster-configuration.

AWS CLI
To update the configuration of an Amazon MSK cluster
The following update-cluster-configuration example updates the configuration of the specified existing MSK cluster. It uses a custom MSK configuration.

```
aws kafka update-cluster-configuration \
    --cluster-arn {{"arn:aws:kafka:us-west-2:123456789012:cluster/MessagingCluster/a1b2c3d4-5678-90ab-cdef-11111EXAMPLE-2"}} \
    --configuration-info {{file://configuration-info.json}} \
    --current-version {{"K21V3IB1VIZYYH"}}
```
Contents of configuration-info.json:

```
{
    "Arn": "arn:aws:kafka:us-west-2:123456789012:configuration/CustomConfiguration/a1b2c3d4-5678-90ab-cdef-11111EXAMPLE-2",
    "Revision": 1
}
```
Output:

```
{
    "ClusterArn": "arn:aws:kafka:us-west-2:123456789012:cluster/MessagingCluster/a1b2c3d4-5678-90ab-cdef-11111EXAMPLE-2",
    "ClusterOperationArn": "arn:aws:kafka:us-west-2:123456789012:cluster-operation/V123450123/a1b2c3d4-1234-abcd-cdef-22222EXAMPLE-2/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
}
```
The output returns an ARN for this update-cluster-configuration operation. To determine if this operation is complete, use the describe-cluster-operation command with this ARN as input.
For more information, see [Update the configuration of an Amazon MSK cluster](https://docs.aws.amazon.com/msk/latest/developerguide/msk-update-cluster-config.html) in the *Amazon Managed Streaming for Apache Kafka Developer Guide*.
+  For API details, see [UpdateClusterConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kafka/update-cluster-configuration.html) in *AWS CLI Command Reference*.
