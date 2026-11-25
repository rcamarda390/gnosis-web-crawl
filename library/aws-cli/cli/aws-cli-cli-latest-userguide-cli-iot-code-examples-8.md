---
title: "AWS IoT examples using AWS CLI: create-dynamic-thing-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: create-dynamic-thing-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-9.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: create-dynamic-thing-group.

## create-dynamic-thing-group

<a name="iot_CreateDynamicThingGroup_cli_topic"></a>

The following code example shows how to use create-dynamic-thing-group.

AWS CLI
To create a dynamic thing group
The following create-dynamic-thing-group example creates a dynamic thing group that contains any thing with a temperature attribute that is greater than 60 degrees. You must enable AWS IoT fleet indexing before you can use dynamic thing groups.

```
aws iot create-dynamic-thing-group \
    --thing-group-name {{"RoomTooWarm"}} \
    --query-string {{"attributes.temperature>60"}}
```
Output:

```
{
    "thingGroupName": "RoomTooWarm",
    "thingGroupArn": "arn:aws:iot:us-west-2:123456789012:thinggroup/RoomTooWarm",
    "thingGroupId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "indexName": "AWS_Things",
    "queryString": "attributes.temperature>60",
    "queryVersion": "2017-09-30"
}
```
For more information, see [Dynamic Thing Groups](https://docs.aws.amazon.com/iot/latest/developerguide/dynamic-thing-groups.html) in the *AWS IoT Developers Guide*.
+  For API details, see [CreateDynamicThingGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/create-dynamic-thing-group.html) in *AWS CLI Command Reference*.

## create-job

<a name="iot_CreateJob_cli_topic"></a>

The following code example shows how to use create-job.

AWS CLI
Example 1: To create a job
The following create-job example creates a simple AWS IoT job that sends a JSON document to the MyRaspberryPi device.

```
aws iot create-job \
    --job-id {{"example-job-01"}} \
    --targets {{"arn:aws:iot:us-west-2:123456789012:thing/MyRaspberryPi"}} \
    --document {{file://example-job.json}} \
    --description {{"example job test"}} \
    --target-selection {{SNAPSHOT}}
```
Contents of example-job.json:

```
{
    "operation": "customJob",
    "otherInfo": "someValue"
}
```
Output:

```
{
    "jobArn": "arn:aws:iot:us-west-2:123456789012:job/example-job-01",
    "jobId": "example-job-01",
    "description": "example job test"
}
```
Example 2: To create a continuous job
The following create-job example creates a job that continues to run after the things specified as targets have completed the job. In this example, the target is a thing group, so when new devices are added to the group, the continuous job runs on those new things.
aws iot create-job --job-id "example-job-04" --targets "arn:aws:iot:us-west-2:123456789012:thinggroup/DeadBulbs" --document file://example-job.json --description "example continuous job" --target-selection CONTINUOUS
Output:

```
{
    "jobArn": "arn:aws:iot:us-west-2:123456789012:job/example-job-04",
    "jobId": "example-job-04",
    "description": "example continuous job"
}
```
For more information, see [Creating and Managing Jobs (CLI)](https://docs.aws.amazon.com/iot/latest/developerguide/manage-job-cli.html) in the *AWS IoT Developer Guide*.
+  For API details, see [CreateJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/create-job.html) in *AWS CLI Command Reference*.

## create-keys-and-certificate

<a name="iot_CreateKeysAndCertificate_cli_topic"></a>

The following code example shows how to use create-keys-and-certificate.

AWS CLI
To create an RSA key pair and issue an X.509 certificate
The following create-keys-and-certificate example creates a 2048-bit RSA key pair and issues an X.509 certificate using the issued public key. Because this is the only time that AWS IoT provides the private key for this certificate, be sure to keep it in a secure location.

```
aws iot create-keys-and-certificate \
    --certificate-pem-outfile {{"myTest.cert.pem"}} \
    --public-key-outfile {{"myTest.public.key"}} \
    --private-key-outfile {{"myTest.private.key"}}
```
Output:
