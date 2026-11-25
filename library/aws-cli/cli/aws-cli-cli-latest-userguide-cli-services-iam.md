---
title: "Using IAM in the AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-iam.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Using IAM in the AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-iam-2.md
---

# Using IAM in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-iam.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using IAM in the AWS CLI.

| An introduction to AWS Identity and Access Management |
| --- |
|  [AWS Videos](https://www.youtube.com/watch?v=Ul6FW4UANGc)  |

You can access the features of AWS Identity and Access Management (IAM) using the AWS Command Line Interface (AWS CLI). To list the AWS CLI commands for IAM, use the following command.

```
aws iam help
```

This topic shows examples of AWS CLI commands that perform common tasks for IAM.

Before you run any commands, set your default credentials. For more information, see [Configuring settings for the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-configure.md).

For more information on the IAM service, see the [AWS Identity and Access Management User Guide](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html).

Topics
+ Creating IAM users and groups
+ Attaching an IAM managed policy to a user
+ Setting an initial password for an IAM user
+ Creating an access key for an IAM user

## Creating IAM users and groups

<a name="cli-services-iam-new-user-group"></a>

To create a group and add a new user to it

1. Use the [create-group](https://docs.aws.amazon.com/cli/latest/reference/iam/create-group.html) command to create the group.

   ```
   $ aws iam create-group --group-name {{MyIamGroup}}
   {
       "Group": {
           "GroupName": "MyIamGroup",
           "CreateDate": "2018-12-14T03:03:52.834Z",
           "GroupId": "AGPAJNUJ2W4IJVEXAMPLE",
           "Arn": "arn:aws:iam::123456789012:group/{{MyIamGroup}}",
           "Path": "/"
       }
   }
   ```

1. Use the [create-user](https://docs.aws.amazon.com/cli/latest/reference/iam/create-user.html) command to create the user.

   ```
   $ aws iam create-user --user-name {{MyUser}}
   {
       "User": {
           "UserName": "{{MyUser}}",
           "Path": "/",
           "CreateDate": "2018-12-14T03:13:02.581Z",
           "UserId": "AIDAJY2PE5XUZ4EXAMPLE",
           "Arn": "arn:aws:iam::123456789012:user/{{MyUser}}"
       }
   }
   ```

1. Use the [add-user-to-group](https://docs.aws.amazon.com/cli/latest/reference/iam/add-user-to-group.html) command to add the user to the group.

   ```
   $ aws iam add-user-to-group --user-name {{MyUser}} --group-name {{MyIamGroup}}
   ```

1. To verify that the MyIamGroup group contains the MyUser, use the [get-group](https://docs.aws.amazon.com/cli/latest/reference/iam/get-group.html) command.

## Creating IAM users and groups (cont. 1)

   ```
   $ aws iam get-group --group-name {{MyIamGroup}}
   {
       "Group": {
           "GroupName": "{{MyIamGroup}}",
           "CreateDate": "2018-12-14T03:03:52Z",
           "GroupId": "AGPAJNUJ2W4IJVEXAMPLE",
           "Arn": "arn:aws:iam::123456789012:group/{{MyIamGroup}}",
           "Path": "/"
       },
       "Users": [
           {
               "UserName": "{{MyUser}}",
               "Path": "/",
               "CreateDate": "2018-12-14T03:13:02Z",
               "UserId": "AIDAJY2PE5XUZ4EXAMPLE",
               "Arn": "arn:aws:iam::123456789012:user/{{MyUser}}"
           }
       ],
       "IsTruncated": "false"
   }
   ```
