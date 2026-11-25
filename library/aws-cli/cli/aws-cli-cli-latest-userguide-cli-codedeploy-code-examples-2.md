---
title: "CodeDeploy examples using AWS CLI: batch-get-applications"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CodeDeploy examples using AWS CLI: batch-get-applications."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-codedeploy-code-examples-3.md
---

# CodeDeploy examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_codedeploy_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CodeDeploy examples using AWS CLI: batch-get-applications.

## batch-get-applications

<a name="codedeploy_BatchGetApplications_cli_topic"></a>

The following code example shows how to use batch-get-applications.

AWS CLI
To get information about multiple applications
The following batch-get-applications example displays information about multiple applications that are associated with the user's AWS account.

```
aws deploy batch-get-applications \
    --application-names {{WordPress_App}} {{MyOther_App}}
```
Output:

```
{
    "applicationsInfo": [
        {
            "applicationName": "WordPress_App",
            "applicationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "createTime": 1407878168.078,
            "linkedToGitHub": false
        },
        {
            "applicationName": "MyOther_App",
            "applicationId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "createTime": 1407453571.63,
            "linkedToGitHub": false
        }
    ]
}
```
For more information, see [View application details with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/applications-view-details.html) in the *AWS CodeDeploy User Guide*.
+  For API details, see [BatchGetApplications](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/deploy/batch-get-applications.html) in *AWS CLI Command Reference*.

## batch-get-deployment-groups

<a name="codedeploy_BatchGetDeploymentGroups_cli_topic"></a>

The following code example shows how to use batch-get-deployment-groups.

AWS CLI
To retrieve information about one or more deployment groups
The following batch-get-deployment-groups example retrieves information about two of the deployment groups that are associated with the specified CodeDeploy application.

```
aws deploy batch-get-deployment-groups \
    --application-name {{my-codedeploy-application}} \
    --deployment-group-names "[\"my-deployment-group-1\",\"my-deployment-group-2\"]"
```
Output:
