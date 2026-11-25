---
title: "AWS Cloud9 examples using AWS CLI: describe-environments"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloud9_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Cloud9 examples using AWS CLI: describe-environments."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloud9-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloud9-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cloud9-code-examples-5.md
---

# AWS Cloud9 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cloud9_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Cloud9 examples using AWS CLI: describe-environments.

## describe-environments

<a name="cloud9_DescribeEnvironments_cli_topic"></a>

The following code example shows how to use describe-environments.

AWS CLI
To get information about AWS Cloud9 development environments
The following describe-environments example gets information about the specified AWS Cloud9 development environments.

```
aws cloud9 describe-environments \
    --environment-ids {{685f892f431b45c2b28cb69eadcdb0EX}} {{349c86d4579e4e7298d500ff57a6b2EX}}
```
Output:

```
{
    "environments": [
        {
            "id": "685f892f431b45c2b28cb69eadcdb0EX",
            "name": "my-demo-ec2-env",
            "description": "Created from CodeStar.",
            "type": "ec2",
            "arn": "arn:aws:cloud9:us-west-2:123456789012:environment:685f892f431b45c2b28cb69eadcdb0EX",
            "ownerArn": "arn:aws:iam::123456789012:user/MyDemoUser",
            "lifecycle": {
                "status": "CREATED"
            }
        },
        {
            "id": "349c86d4579e4e7298d500ff57a6b2EX",
            "name": "my-demo-ssh-env",
            "description": "",
            "type": "ssh",
            "arn": "arn:aws:cloud9:us-west-2:123456789012:environment:349c86d4579e4e7298d500ff57a6b2EX",
            "ownerArn": "arn:aws:iam::123456789012:user/MyDemoUser",
            "lifecycle": {
                "status": "CREATED"
            }
        }
    ]
}
```
For more information, see [Working with environments in AWS Cloud9](https://docs.aws.amazon.com/cloud9/latest/user-guide/environments.html) in the *AWS Cloud9 User Guide*.
+  For API details, see [DescribeEnvironments](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloud9/describe-environments.html) in *AWS CLI Command Reference*.

## list-environments

<a name="cloud9_ListEnvironments_cli_topic"></a>

The following code example shows how to use list-environments.

AWS CLI
To get a list of available AWS Cloud9 development environment identifiers
The following list-environments example gets a list of available AWS Cloud9 development environment identifiers.

```
aws cloud9 list-environments
```
Output:

```
{
    "environmentIds": [
        "685f892f431b45c2b28cb69eadcdb0EX",
        "1980b80e5f584920801c09086667f0EX"
    ]
}
```
For more information, see [Working with environments in AWS Cloud9](https://docs.aws.amazon.com/cloud9/latest/user-guide/environments.html) in the *AWS Cloud9 User Guide*.
+  For API details, see [ListEnvironments](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloud9/list-environments.html) in *AWS CLI Command Reference*.

## update-environment-membership

<a name="cloud9_UpdateEnvironmentMembership_cli_topic"></a>

The following code example shows how to use update-environment-membership.

AWS CLI
To change the settings of an existing environment member for an AWS Cloud9 development environment
The following update-environment-membership example changes the settings of the specified existing environment member for the specified AWS Cloud9 development environment.

```
aws cloud9 update-environment-membership \
    --environment-id {{8a34f51ce1e04a08882f1e811bd706EX}} \
    --user-arn {{arn:aws:iam::123456789012:user/AnotherDemoUser}} \
    --permissions {{read-only}}
```
Output:

```
{
    "membership": {
        "environmentId": "8a34f51ce1e04a08882f1e811bd706EX",
        "userId": "AIDAJ3LOROMOUXTBSU6EX",
        "userArn": "arn:aws:iam::123456789012:user/AnotherDemoUser",
        "permissions": "read-only"
    }
}
```
For more information, see [Working with shared environment in AWS Cloud9](https://docs.aws.amazon.com/cloud9/latest/user-guide/share-environment.html) in the *AWS Cloud9 User Guide*.
+  For API details, see [UpdateEnvironmentMembership](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cloud9/update-environment-membership.html) in *AWS CLI Command Reference*.
