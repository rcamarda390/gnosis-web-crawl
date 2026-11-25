---
title: "CodeDeploy examples using AWS CLI: list-tags-for-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeDeploy examples using AWS CLI: list-tags-for-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-19.md
---

# CodeDeploy examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeDeploy examples using AWS CLI: list-tags-for-resource.

## list-tags-for-resource

<a name="codedeploy_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list tags for a resource (application)
The following list-tags-for-resource example lists the tags applied to an application named testApp in CodeDeploy.

```
aws deploy list-tags-for-resource \
    --resource-arn {{arn:aws:codedeploy:us-west-2:123456789012:application:testApp}}
```
Output:

```
{
    "Tags": [
        {
            "Key": "Type",
            "Value": "testType"
        },
        {
            "Key": "Name",
            "Value": "testName"
        }
    ]
}
```
For more information, see [Tagging instances for deployment groups in CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-tagging.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## push

<a name="codedeploy_Push_cli_topic"></a>

The following code example shows how to use push.

AWS CLI
To bundle and deploy an AWS CodeDeploy compatible application revision to Amazon S3
The following push example bundles and deploys an application revision to Amazon S3 and then associates the application revision with the specified application.

```
aws deploy push \
    --application-name {{WordPress_App}} \
    --description {{"This is my deployment"}} \
    --ignore-hidden-files \
    --s3-location {{s3://CodeDeployDemoBucket/WordPressApp.zip}} \
    --source {{/tmp/MyLocalDeploymentFolder/}}
```
The output describes how to use the create-deployment command to create a deployment that uses the uploaded application revision.
Output:

```
To deploy with this revision, run:
aws deploy create-deployment --application-name WordPress_App --deployment-config-name <deployment-config-name> --deployment-group-name <deployment-group-name> --s3-location bucket=CodeDeployDemoBucket,key=WordPressApp.zip,bundleType=zip,eTag="cecc9b8EXAMPLE50a6e71fdb88EXAMPLE",version=LFsJAUdEXAMPLEfvKtvi79L8EXAMPLE
```
For more information, see [Push a revision for CodeDeploy to Amazon S3 (EC2/On-Premises deployments only)](https://docs.aws.amazon.com/codedeploy/latest/userguide/application-revisions-push.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [Push](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/push.html) in *AWS CLI Command Reference*.

## register-application-revision

<a name="codedeploy_RegisterApplicationRevision_cli_topic"></a>

The following code example shows how to use register-application-revision.

AWS CLI
To register information about an already-uploaded application revision
The following register-application-revision example registers information about an already-uploaded application revision stored in Amazon S3 with AWS CodeDeploy.

```
aws deploy register-application-revision \
    --application-name {{WordPress_App}} \
    --description {{"Revised WordPress application"}} \
    --s3-location {{bucket=CodeDeployDemoBucket,key=RevisedWordPressApp.zip,bundleType=zip,eTag=cecc9b8a08eac650a6e71fdb88EXAMPLE}}
```
This command produces no output.
For more information, see [Register an application revision in Amazon S3 with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/application-revisions-register.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [RegisterApplicationRevision](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/register-application-revision.html) in *AWS CLI Command Reference*.
