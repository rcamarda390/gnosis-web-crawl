---
title: "Lightsail examples using AWS CLI: delete-domain-entry"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lightsail examples using AWS CLI: delete-domain-entry."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lightsail-code-examples-18.md
---

# Lightsail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lightsail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lightsail examples using AWS CLI: delete-domain-entry.

## delete-domain-entry

<a name="lightsail_DeleteDomainEntry_cli_topic"></a>

The following code example shows how to use delete-domain-entry.

AWS CLI
To delete a domain entry (DNS record)
The following delete-domain-entry example deletes the specified domain entry from an existing domain.
Note: Lightsail's domain-related API operations are available in only the us-east-1 Region. If your CLI profile is configured to use a different Region, you must include the --region us-east-1 parameter or the command fails.

```
aws lightsail delete-domain-entry \
    --region {{us-east-1}} \
    --domain-name {{example.com}} \
    --domain-entry {{name=123.example.com,target=192.0.2.0,type=A}}
```
Output:

```
{
    "operation": {
        "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "resourceName": "example.com ",
        "resourceType": "Domain",
        "createdAt": 1569874157.005,
        "location": {
            "availabilityZone": "all",
            "regionName": "global"
        },
        "isTerminal": true,
        "operationType": "DeleteDomainEntry",
        "status": "Succeeded",
        "statusChangedAt": 1569874157.005
    }
}
```
For more information, see [Edit a Lightsail DNS zone](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-edit-or-delete-a-dns-zone.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [DeleteDomainEntry](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/delete-domain-entry.html) in *AWS CLI Command Reference*.

## delete-domain

<a name="lightsail_DeleteDomain_cli_topic"></a>

The following code example shows how to use delete-domain.

AWS CLI
To delete a domain (DNS zone)
The following delete-domain example deletes the specified domain and all of the entries in the domain (DNS records).
Note: Lightsail's domain-related API operations are available in only the us-east-1 Region. If your CLI profile is configured to use a different Region, you must include the --region us-east-1 parameter or the command fails.

```
aws lightsail delete-domain \
    --region {{us-east-1}} \
    --domain-name {{example.com}}
```
Output:

```
{
    "operation": {
        "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "resourceName": "example.com",
        "resourceType": "Domain",
        "createdAt": 1569873788.13,
        "location": {
            "availabilityZone": "all",
            "regionName": "global"
        },
        "isTerminal": true,
        "operationType": "DeleteDomain",
        "status": "Succeeded",
        "statusChangedAt": 1569873788.13
    }
}
```
For more information, see [Delete a DNS zone in Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/lightsail-delete-dns-zone.html) in the *Amazon Lightsail User Guide*.
+  For API details, see [DeleteDomain](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lightsail/delete-domain.html) in *AWS CLI Command Reference*.
