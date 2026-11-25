---
title: "MemoryDB examples using AWS CLI: delete-subnet-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_memorydb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MemoryDB examples using AWS CLI: delete-subnet-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples-6.md
---

# MemoryDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_memorydb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MemoryDB examples using AWS CLI: delete-subnet-group.

## delete-subnet-group

<a name="memorydb_DeleteSubnetGroup_cli_topic"></a>

The following code example shows how to use delete-subnet-group.

AWS CLI
To delete a subnet group
The following delete-subnet-group example deletes a subnet.

```
aws memorydb delete-subnet-group \
    --subnet-group-name {{mysubnetgroup}}
```
Output:

```
{
    "SubnetGroup": {
        "Name": "mysubnetgroup",
        "Description": "my subnet group",
        "VpcId": "vpc-86xxxx4fc",
        "Subnets": [
            {
                "Identifier": "subnet-56xxx61b",
                "AvailabilityZone": {
                    "Name": "us-west-2a"
                }
            }
        ],
        "ARN": "arn:aws:memorydb:us-west-2:491658xxxxxx:subnetgroup/mysubnetgroup"
    }
}
```
For more information, see [Deleting a subnet group](https://docs.aws.amazon.com/memorydb/latest/devguide/subnetgroups.deleting.html) in the *MemoryDB User Guide*.
+  For API details, see [DeleteSubnetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/delete-subnet-group.html) in *AWS CLI Command Reference*.

## delete-user

<a name="memorydb_DeleteUser_cli_topic"></a>

The following code example shows how to use delete-user.

AWS CLI
To delete a user
The following delete-user example deletes a user.

```
aws memorydb delete-user \
    --user-name {{my-user}}
```
Output:

```
{
    "User": {
        "Name": "my-user",
        "Status": "deleting",
        "AccessString": "on ~app::* resetchannels -@all +@read",
        "ACLNames": [
            "my-acl"
        ],
        "MinimumEngineVersion": "6.2",
        "Authentication": {
            "Type": "password",
            "PasswordCount": 1
        },
        "ARN": "arn:aws:memorydb:us-west-2:491658xxxxxx:user/my-user"
    }
}
```
For more information, see [Authenticating users with Access Control Lists](https://docs.aws.amazon.com/memorydb/latest/devguide/clusters.acls.html) in the *MemoryDB User Guide*.
+  For API details, see [DeleteUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/delete-user.html) in *AWS CLI Command Reference*.

## describe-acls

<a name="memorydb_DescribeAcls_cli_topic"></a>

The following code example shows how to use describe-acls.

AWS CLI
To return a list of ACLs
The following describe-acls example returns a list of ACLs.

```
aws memorydb describe-acls
```
Output:

```
{
    "ACLs": [
        {
            "Name": "open-access",
            "Status": "active",
            "UserNames": [
                "default"
            ],
            "MinimumEngineVersion": "6.2",
            "Clusters": [],
            "ARN": "arn:aws:memorydb:us-west-2:491658xxxxxx:acl/open-access"
        },
        {
            "Name": "my-acl",
            "Status": "active",
            "UserNames": [],
            "MinimumEngineVersion": "6.2",
            "Clusters": [
                "my-cluster"
            ],
            "ARN": "arn:aws:memorydb:us-west-2:49165xxxxxxx:acl/my-acl"
        }
    ]
}
```
For more information, see [Authenticating users with Access Control Lists](https://docs.aws.amazon.com/memorydb/latest/devguide/clusters.acls.html) in the *MemoryDB User Guide*.
+  For API details, see [DescribeAcls](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/describe-acls.html) in *AWS CLI Command Reference*.
