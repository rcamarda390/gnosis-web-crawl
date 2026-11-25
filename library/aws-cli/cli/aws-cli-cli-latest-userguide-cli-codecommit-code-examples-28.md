---
title: "CodeCommit examples using AWS CLI: put-repository-triggers"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeCommit examples using AWS CLI: put-repository-triggers."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-27.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codecommit-code-examples-29.md
---

# CodeCommit examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codecommit_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeCommit examples using AWS CLI: put-repository-triggers.

## put-repository-triggers

<a name="codecommit_PutRepositoryTriggers_cli_topic"></a>

The following code example shows how to use put-repository-triggers.

AWS CLI
To add or update a trigger in a repository
The following put-repository-triggers example updates triggers named MyFirstTrigger and MySecondTrigger using an already-created JSON file (here named MyTriggers.json) that contains the structure of all the triggers for a repository named MyDemoRepo. To learn how to get the JSON for existing triggers, see the get-repository-triggers command.

```
aws codecommit put-repository-triggers \
    --cli-input-json {{file://MyTriggers.json}}
```
Contents of MyTriggers.json:

```
{
    "repositoryName": "MyDemoRepo",
    "triggers": [
        {
            "destinationArn": "arn:aws:sns:us-west-2:80398EXAMPLE:MyCodeCommitTopic",
            "branches": [
                "main",
                "preprod"
            ],
            "name": "MyFirstTrigger",
            "customData": "",
            "events": [
                "all"
            ]
        },
        {
            "destinationArn": "arn:aws:lambda:us-west-2:123456789012:function:MyCodeCommitPythonFunction",
            "branches": [],
            "name": "MySecondTrigger",
            "customData": "EXAMPLE",
            "events": [
                "all"
            ]
        }
    ]
}
```
Output:

```
{
    "configurationId": "6fa51cd8-35c1-EXAMPLE"
}
```
For more information, see [Edit triggers for an AWS CodeCommit repository](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-notify-edit.html) in the *AWS CodeCommit User Guide*.
+  For API details, see [PutRepositoryTriggers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/put-repository-triggers.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="codecommit_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add AWS tags to an existing repository
The following tag-resource example tags the specified repository with two tags.

```
aws codecommit tag-resource \
    --resource-arn {{arn:aws:codecommit:us-west-2:123456789012:MyDemoRepo}} \
    --tags {{Status=Secret,Team=Saanvi}}
```
This command produces no output.
For more information, see [Add a Tag to a Repository](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-tag-repository-add.html#how-to-tag-repository-add-cli) in the *AWS CodeCommit User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/tag-resource.html) in *AWS CLI Command Reference*.

## test-repository-triggers

<a name="codecommit_TestRepositoryTriggers_cli_topic"></a>

The following code example shows how to use test-repository-triggers.

AWS CLI
To test triggers in a repository
The following test-repository-triggers example tests a trigger named MyFirstTrigger in an AWS CodeCommit repository named MyDemoRepo. In this example, events in the repository trigger notifications from an Amazon Simple Notification Service (Amazon SNS) topic.

```
aws codecommit test-repository-triggers \
    --repository-name {{MyDemoRepo}} \
    --triggers {{name=MyFirstTrigger,destinationArn=arn:aws:sns:us-west-2:123456789012:MyCodeCommitTopic,branches=mainline,preprod,events=all}}
```
Output:

```
{
    "successfulExecutions": [
        "MyFirstTrigger"
    ],
    "failedExecutions": []
}
```
For more information, see [Test triggers for an AWS CodeCommit repository](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-notify-test.html) in the *AWS CodeCommit User Guide*.
+  For API details, see [TestRepositoryTriggers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/codecommit/test-repository-triggers.html) in *AWS CLI Command Reference*.
