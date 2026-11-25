---
title: "Amazon EMR examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EMR examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-emr-code-examples-2.md
---

# Amazon EMR examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_emr_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EMR examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon EMR.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## add-instance-fleet

<a name="emr_AddInstanceFleet_cli_topic"></a>

The following code example shows how to use add-instance-fleet.

AWS CLI
To add a task instance fleet to a cluster
The following add-instance-fleet example adds a new task instance fleet to the cluster specified.

```
aws emr add-instance-fleet \
    --cluster-id '{{j-12ABCDEFGHI34JK}}' \
    --instance-fleet InstanceFleetType=TASK,TargetSpotCapacity=1,LaunchSpecifications={SpotSpecification='{TimeoutDurationMinutes=20,TimeoutAction=TERMINATE_CLUSTER}'},InstanceTypeConfigs=['{InstanceType=m3.xlarge,BidPrice=0.5}']
```
Output:

```
{
    "ClusterId": "j-12ABCDEFGHI34JK",
    "InstanceFleetId": "if-23ABCDEFGHI45JJ"
}
```
For more information, see [Planning and configuring instance fleets for your Amazon EMR cluster](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-instance-fleet.html) in the *Amazon EMR Management Guide*.
+  For API details, see [AddInstanceFleet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/emr/add-instance-fleet.html) in *AWS CLI Command Reference*.

## add-steps

<a name="emr_AddSteps_cli_topic"></a>

The following code example shows how to use add-steps.

AWS CLI
Example 1: To add Custom JAR steps to a cluster
The following add-steps example adds two Custom JAR steps to the specified cluster.

```
aws emr add-steps \
    --cluster-id {{j-XXXXXXXX}} \
    --steps {{Type=CUSTOM_JAR,Name=CustomJAR,ActionOnFailure=CONTINUE,Jar=s3://amzn-s3-demo-bucket/mytest.jar,Args=arg1,arg2,arg3}} {{Type=CUSTOM_JAR,Name=CustomJAR,ActionOnFailure=CONTINUE,Jar=s3://amzn-s3-demo-bucket/mytest.jar,MainClass=mymainclass,Args=arg1,arg2,arg3}}
```
Required parameters:

```
Jar
```
Optional parameters:

```
Type, Name, ActionOnFailure, Args
```
Output:

```
{
    "StepIds":[
        "s-XXXXXXXX",
        "s-YYYYYYYY"
    ]
}
```
Example 2: To add Streaming steps to a cluster
The following add-steps example adds a Streaming step to the specified cluster.

```
aws emr add-steps \
    --cluster-id {{j-XXXXXXXX}} \
    --steps Type=STREAMING,Name='Streaming Program',ActionOnFailure=CONTINUE,Args=[-files,s3://elasticmapreduce/samples/wordcount/wordSplitter.py,-mapper,wordSplitter.py,-reducer,aggregate,-input,s3://elasticmapreduce/samples/wordcount/input,-output,s3://amzn-s3-demo-bucket/wordcount/output]
```
Required parameters:

```
Type, Args
```
Optional parameters:

```
Name, ActionOnFailure
```
The following add-steps example adds the Streaming step that is defined in the step.json file.

```
aws emr add-steps \
    --cluster-id {{j-XXXXXXXX}} \
    --steps {{file://./step.json}}
```
Contents of step.json:
