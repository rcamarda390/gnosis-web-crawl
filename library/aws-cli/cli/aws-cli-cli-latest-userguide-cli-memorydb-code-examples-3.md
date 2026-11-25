---
title: "MemoryDB examples using AWS CLI: create-subnet-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_memorydb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use MemoryDB examples using AWS CLI: create-subnet-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-memorydb-code-examples-4.md
---

# MemoryDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_memorydb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MemoryDB examples using AWS CLI: create-subnet-group.

## create-subnet-group

<a name="memorydb_CreateSubnetGroup_cli_topic"></a>

The following code example shows how to use create-subnet-group.

AWS CLI
To create a subnet group
The following create-subnet-group example creates a subnet group.

```
aws memorydb create-subnet-group \
    --subnet-group-name {{mysubnetgroup}} \
    --description {{"my subnet group"}} \
    --subnet-ids {{subnet-5623xxxx}}
```
Output:

```
{
    "SubnetGroup": {
        "Name": "mysubnetgroup",
        "Description": "my subnet group",
        "VpcId": "vpc-86257xxx",
        "Subnets": [
            {
                "Identifier": "subnet-5623xxxx",
                "AvailabilityZone": {
                    "Name": "us-west-2a"
                }
            }
        ],
        "ARN": "arn:aws:memorydb:us-west-2:491658xxxxxx:subnetgroup/mysubnetgroup"
    }
}
```
For more information, see [Creating a subnet group](https://docs.aws.amazon.com/memorydb/latest/devguide/subnetgroups.creating.html) in the *MemoryDB User Guide*.
+  For API details, see [CreateSubnetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/create-subnet-group.html) in *AWS CLI Command Reference*.

## create-user

<a name="memorydb_CreateUser_cli_topic"></a>

The following code example shows how to use create-user.

AWS CLI
To creat a user
The following create-user example creates a new user.

```
aws memorydb create-user \
    --user-name {{user-name-1}} \
    --access-string {{"~objects:* ~items:* ~public:*"}} \
    --authentication-mode Passwords="enterapasswordhere",Type=password
```
Output:

```
{
    "User": {
        "Name": "user-name-1",
        "Status": "active",
        "AccessString": "off ~objects:* ~items:* ~public:* resetchannels -@all",
        "ACLNames": [],
        "MinimumEngineVersion": "6.2",
        "Authentication": {
            "Type": "password",
            "PasswordCount": 1
        },
        "ARN": "arn:aws:memorydb:us-west-2:491658xxxxxx:user/user-name-1"
    }
}
```
For more information, see [Authenticating users with Access Control Lists](https://docs.aws.amazon.com/memorydb/latest/devguide/clusters.acls.html) in the *MemoryDB User Guide*.
+  For API details, see [CreateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/create-user.html) in *AWS CLI Command Reference*.

## delete-acl

<a name="memorydb_DeleteAcl_cli_topic"></a>

The following code example shows how to use delete-acl.

AWS CLI
To delete an ACL
The following delete-acl example deletes an Access control list.

```
aws memorydb delete-acl \
    --acl-name {{"new-acl-1"}}
```
Output:

```
{
    "ACL": {
        "Name": "new-acl-1",
        "Status": "deleting",
        "UserNames": [
            "pat"
        ],
        "MinimumEngineVersion": "6.2",
        "Clusters": [],
        "ARN": "arn:aws:memorydb:us-west-2:491658xxxxxx:acl/new-acl-1"
    }
}
```
For more information, see [Authenticating users with Access Control Lists](https://docs.aws.amazon.com/memorydb/latest/devguide/clusters.acls.html) in the *MemoryDB User Guide*.
+  For API details, see [DeleteAcl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/memorydb/delete-acl.html) in *AWS CLI Command Reference*.
