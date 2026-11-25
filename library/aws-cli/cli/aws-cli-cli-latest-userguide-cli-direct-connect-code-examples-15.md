---
title: "Direct Connect examples using AWS CLI: delete-lag"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Direct Connect examples using AWS CLI: delete-lag."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-16.md
---

# Direct Connect examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Direct Connect examples using AWS CLI: delete-lag.

## delete-lag

<a name="direct-connect_DeleteLag_cli_topic"></a>

The following code example shows how to use delete-lag.

AWS CLI
To delete a LAG
The following delete-lag example deletes the specified LAG.

```
aws directconnect delete-lag \
    --lag-id {{dxlag-ffrhowd9}}
```
Output:

```
{
    "awsDevice": "EqDC2-4h6ce2r1bes6",
    "numberOfConnections": 0,
    "lagState": "deleted",
    "ownerAccount": "123456789012",
    "lagName": "TestLAG",
    "connections": [],
    "lagId": "dxlag-ffrhowd9",
    "minimumLinks": 0,
    "connectionsBandwidth": "1Gbps",
    "region": "us-west-2",
    "location": "EqDC2"
}
```
For more information, see [Delete a Direct Connect endpoint LAG](https://docs.aws.amazon.com/directconnect/latest/UserGuide/delete-lag.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [DeleteLag](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/delete-lag.html) in *AWS CLI Command Reference*.

## delete-virtual-interface

<a name="direct-connect_DeleteVirtualInterface_cli_topic"></a>

The following code example shows how to use delete-virtual-interface.

AWS CLI
To delete a virtual interface
The following delete-virtual-interface example deletes the specified virtual interface.

```
aws directconnect delete-virtual-interface \
    --virtual-interface-id {{dxvif-ffhhk74f}}
```
Output:

```
{
    "virtualInterfaceState": "deleting"
}
```
For more information, see [Delete a Direct Connect virtual interface](https://docs.aws.amazon.com/directconnect/latest/UserGuide/deletevif.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [DeleteVirtualInterface](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/delete-virtual-interface.html) in *AWS CLI Command Reference*.

## describe-connection-loa

<a name="direct-connect_DescribeConnectionLoa_cli_topic"></a>

The following code example shows how to use describe-connection-loa.

AWS CLI
Example 1: To describe your LOA-CFA for a connection (Linux and macOS)
The following describe-connection-loa example describes your LOA-CFA for connection dxcon-fh6ayh1d. The contents of the LOA-CFA are base64-encoded. This command uses the --output and --query parameters to control the output and extract the contents of the loaContent structure. The final part of the command decodes the content using the base64 utility, and sends the output to a PDF file.

```
aws directconnect describe-connection-loa \
    --connection-id {{dxcon-fh6ayh1d}} \
    --query {{loa.loaContent}} \
    --output {{text}} {{|}} {{base64}} --decode {{>}} {{myLoaCfa.pdf}}
```
This command produces no output. The decoded content is written to myLoaCfa.pdf.
For more information, see [Download the Direct Connect LOA-CFA](https://docs.aws.amazon.com/directconnect/latest/UserGuide/download-loa-cfa.html) in the *AWS Direct Connect User Guide*.
Example 2: To describe your LOA-CFA for a connection (Windows)
The following describe-connection-loa example describes your LOA-CFA for connection dxcon-fh6ayh1d on a Windows computer. The previous example requires the use of the base64 utility to decode the output, but on Windows you can use certutil instead. The first command uses the --output and --query parameters to control the output and extract the contents of the loaContent structure to a file called myLoaCfa.base64.

```
aws directconnect describe-connection-loa {{^}}
    --connection-id {{dxcon-fh6ayh1d}} {{^}}
    --query {{loa.loaContent}} {{^}}
    --output {{text}} {{>}} {{myLoaCfa.base64}}
```
This command produces no output. Its output is redirected to myLoaCfa.base64.
The second command uses the certutil utility to decode the file and send the output to a PDF file.
