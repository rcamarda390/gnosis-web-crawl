---
title: "AWS IoT Things Graph examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotthingsgraph_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT Things Graph examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotthingsgraph-code-examples-2.md
---

# AWS IoT Things Graph examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotthingsgraph_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT Things Graph examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with AWS IoT Things Graph.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## associate-entity-to-thing

<a name="iotthingsgraph_AssociateEntityToThing_cli_topic"></a>

The following code example shows how to use associate-entity-to-thing.

AWS CLI
To associate a thing with a device
The following associate-entity-to-thing example associates a thing with a device. The example uses a motion sensor device that is in the public namespace.

```
aws iotthingsgraph associate-entity-to-thing \
    --thing-name {{"MotionSensorName"}} \
    --entity-id {{"urn:tdm:aws/examples:Device:HCSR501MotionSensor"}}
```
This command produces no output.
+  For API details, see [AssociateEntityToThing](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/associate-entity-to-thing.html) in *AWS CLI Command Reference*.

## create-flow-template

<a name="iotthingsgraph_CreateFlowTemplate_cli_topic"></a>

The following code example shows how to use create-flow-template.

AWS CLI
To create a flow
The following create-flow-template example creates a flow (workflow). The value of MyFlowDefinition is the GraphQL that models the flow.

```
aws iotthingsgraph create-flow-template \
    --definition language=GRAPHQL,text="MyFlowDefinition"
```
Output:

```
{
    "summary": {
        "createdAt": 1559248067.545,
        "id": "urn:tdm:us-west-2/123456789012/default:Workflow:MyFlow",
        "revisionNumber": 1
    }
}
```
+  For API details, see [CreateFlowTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/create-flow-template.html) in *AWS CLI Command Reference*.

## create-system-instance

<a name="iotthingsgraph_CreateSystemInstance_cli_topic"></a>

The following code example shows how to use create-system-instance.

AWS CLI
To create a system instance
The following create-system-instance example creates a system instance. The value of MySystemInstanceDefinition is the GraphQL that models the system instance.

```
aws iotthingsgraph create-system-instance \
    --definition language=GRAPHQL,text="MySystemInstanceDefinition" \
    --target {{CLOUD}} \
    --flow-actions-role-arn {{arn:aws:iam::123456789012:role/MyThingsGraphRole}}
```
Output:

```
{
    "summary": {
        "id": "urn:tdm:us-west-2/123456789012/default:Deployment:Room218",
        "arn": "arn:aws:iotthingsgraph:us-west-2:123456789012:Deployment/default/Room218",
        "status": "NOT_DEPLOYED",
        "target": "CLOUD",
        "createdAt": 1559249315.208,
        "updatedAt": 1559249315.208
    }
}
```
+  For API details, see [CreateSystemInstance](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/create-system-instance.html) in *AWS CLI Command Reference*.

## create-system-template

<a name="iotthingsgraph_CreateSystemTemplate_cli_topic"></a>

The following code example shows how to use create-system-template.

AWS CLI
To create a system
The following create-system-template example creates a system. The value of MySystemDefinition is the GraphQL that models the system.

```
aws iotthingsgraph create-system-template \
    --definition language=GRAPHQL,text="MySystemDefinition"
```
Output:

```
{
    "summary": {
        "createdAt": 1559249776.254,
        "id": "urn:tdm:us-west-2/123456789012/default:System:MySystem",
        "arn": "arn:aws:iotthingsgraph:us-west-2:123456789012:System/default/MySystem",
        "revisionNumber": 1
    }
}
```
+  For API details, see [CreateSystemTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotthingsgraph/create-system-template.html) in *AWS CLI Command Reference*.
