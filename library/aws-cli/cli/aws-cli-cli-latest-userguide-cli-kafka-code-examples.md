---
title: "Amazon MSK examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_kafka_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon MSK examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-kafka-code-examples-2.md
---

# Amazon MSK examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_kafka_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon MSK examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon MSK.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-cluster

<a name="kafka_CreateCluster_cli_topic"></a>

The following code example shows how to use create-cluster.

AWS CLI
To create an Amazon MSK cluster
The following create-cluster example creates an MSK cluster named MessagingCluster with three broker nodes. A JSON file named brokernodegroupinfo.json specifies the three subnets over which you want Amazon MSK to distribute the broker nodes. This example doesn't specify the monitoring level, so the cluster gets the DEFAULT level.

```
aws kafka create-cluster \
    --cluster-name {{"MessagingCluster"}} \
    --broker-node-group-info {{file://brokernodegroupinfo.json}} \
    --kafka-version {{"2.2.1"}} \
    --number-of-broker-nodes {{3}}
```
Contents of brokernodegroupinfo.json:

```
{
    "InstanceType": "kafka.m5.xlarge",
    "BrokerAZDistribution": "DEFAULT",
    "ClientSubnets": [
        "subnet-0123456789111abcd",
        "subnet-0123456789222abcd",
        "subnet-0123456789333abcd"
    ]
}
```
Output:

```
{
    "ClusterArn": "arn:aws:kafka:us-west-2:123456789012:cluster/MessagingCluster/a1b2c3d4-5678-90ab-cdef-11111EXAMPLE-2",
    "ClusterName": "MessagingCluster",
    "State": "CREATING"
}
```
For more information, see [Create an MSK Provisioned cluster](https://docs.aws.amazon.com/msk/latest/developerguide/msk-create-cluster.html) in the *Amazon Managed Streaming for Apache Kafka Developer Guide*.
+  For API details, see [CreateCluster](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kafka/create-cluster.html) in *AWS CLI Command Reference*.

## create-configuration

<a name="kafka_CreateConfiguration_cli_topic"></a>

The following code example shows how to use create-configuration.

AWS CLI
To create a custom Amazon MSK configuration
The following create-configuration example creates a custom MSK configuration with the server properties that are specified in the input file.

```
aws kafka create-configuration \
    --name {{"CustomConfiguration"}} \
    --description {{"Topic autocreation enabled; Apache ZooKeeper timeout 2000 ms; Log rolling 604800000 ms."}} \
    --kafka-versions {{"2.2.1"}} \
    --server-properties {{fileb://configuration.txt}}
```
Contents of configuration.txt:

```
auto.create.topics.enable = true
zookeeper.connection.timeout.ms = 2000
log.roll.ms = 604800000
```
This command produces no output. Output:

```
{
    "Arn": "arn:aws:kafka:us-west-2:123456789012:configuration/CustomConfiguration/a1b2c3d4-5678-90ab-cdef-11111EXAMPLE-2",
    "CreationTime": "2019-10-09T15:26:05.548Z",
    "LatestRevision":
        {
            "CreationTime": "2019-10-09T15:26:05.548Z",
            "Description": "Topic autocreation enabled; Apache ZooKeeper timeout 2000 ms; Log rolling 604800000 ms.",
            "Revision": 1
        },
    "Name": "CustomConfiguration"
}
```
For more information, see [Amazon MSK Configuration Operations](https://docs.aws.amazon.com/msk/latest/developerguide/msk-configuration-operations.html) in the *Amazon Managed Streaming for Apache Kafka Developer Guide*.
+  For API details, see [CreateConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/kafka/create-configuration.html) in *AWS CLI Command Reference*.

## describe-cluster

<a name="kafka_DescribeCluster_cli_topic"></a>

The following code example shows how to use describe-cluster.

AWS CLI
To describe a cluster
The following describe-cluster example describes an Amazon MSK cluster.

```
aws kafka describe-cluster \
    --cluster-arn {{arn:aws:kafka:us-west-2:123456789012:cluster/demo-cluster-1/6357e0b2-0e6a-4b86-a0b4-70df934c2e31-5}}
```
Output:
