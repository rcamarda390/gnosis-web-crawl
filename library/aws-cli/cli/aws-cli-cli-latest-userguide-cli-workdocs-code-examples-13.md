---
title: "WorkDocs examples using AWS CLI: update-user"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use WorkDocs examples using AWS CLI: update-user."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples-12.md
---

# WorkDocs examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use WorkDocs examples using AWS CLI: update-user.

## update-user

<a name="workdocs_UpdateUser_cli_topic"></a>

The following code example shows how to use update-user.

AWS CLI
To update a user
The following update-user example updates the time zone for the specified user.

```
aws workdocs update-user \
    --user-id {{"S-1-1-11-1111111111-2222222222-3333333333-3333&d-926726012c"}} \
    --time-zone-id {{"America/Los_Angeles"}}
```
Output:

```
{
    "User": {
        "Id": "S-1-1-11-1111111111-2222222222-3333333333-3333&d-926726012c",
        "Username": "exampleUser",
        "EmailAddress": "exampleUser@site.awsapps.com",
        "GivenName": "Example",
        "Surname": "User",
        "OrganizationId": "d-926726012c",
        "RootFolderId": "c5eceb5e1a2d1d460c9d1af8330ae117fc8d39bb1d3ed6acd0992d5ff192d986",
        "RecycleBinFolderId": "6ca20102926ad15f04b1d248d6d6e44f2449944eda5c758f9a1e9df6a6b7fa66",
        "Status": "ACTIVE",
        "Type": "USER",
        "TimeZoneId": "America/Los_Angeles",
        "Storage": {
            "StorageUtilizedInBytes": 0,
            "StorageRule": {
                "StorageAllocatedInBytes": 53687091200,
                "StorageType": "QUOTA"
            }
        }
    }
}
```
+  For API details, see [UpdateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/update-user.html) in *AWS CLI Command Reference*.
