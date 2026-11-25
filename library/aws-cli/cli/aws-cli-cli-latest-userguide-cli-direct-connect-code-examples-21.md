---
title: "Direct Connect examples using AWS CLI: describe-lags (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Direct Connect examples using AWS CLI: describe-lags (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-20.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-22.md
---

# Direct Connect examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Direct Connect examples using AWS CLI: describe-lags (cont. 1).

## describe-lags (cont. 1)

```
{
    "lags": [
        {
            "awsDevice": "EqDC2-19y7z3m17xpuz",
            "numberOfConnections": 2,
            "lagState": "down",
            "ownerAccount": "123456789012",
            "lagName": "DA-LAG",
            "connections": [
                {
                    "ownerAccount": "123456789012",
                    "connectionId": "dxcon-ffnikghc",
                    "lagId": "dxlag-fgsu9erb",
                    "connectionState": "requested",
                    "bandwidth": "10Gbps",
                    "location": "EqDC2",
                    "connectionName": "Requested Connection 1 for Lag dxlag-fgsu9erb",
                    "region": "us-west-2"
                },
                {
                    "ownerAccount": "123456789012",
                    "connectionId": "dxcon-fglgbdea",
                    "lagId": "dxlag-fgsu9erb",
                    "connectionState": "requested",
                    "bandwidth": "10Gbps",
                    "location": "EqDC2",
                    "connectionName": "Requested Connection 2 for Lag dxlag-fgsu9erb",
                    "region": "us-west-2"
                }
            ],
            "lagId": "dxlag-fgsu9erb",
            "minimumLinks": 0,
            "connectionsBandwidth": "10Gbps",
            "region": "us-west-2",
            "location": "EqDC2"
        }
    ]
}
```
For more information, see [View LAG details at a Direct Connect endpoint](https://docs.aws.amazon.com/directconnect/latest/UserGuide/view-lag.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [DescribeLags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/describe-lags.html) in *AWS CLI Command Reference*.

## describe-loa

<a name="direct-connect_DescribeLoa_cli_topic"></a>

The following code example shows how to use describe-loa.

AWS CLI
Example 1: To describe your LOA-CFA for a connection (Linux and macOS)
The following describe-loa example describes your LOA-CFA for connection dxcon-fh6ayh1d. The contents of the LOA-CFA are base64-encoded. This command uses the --output and --query parameters to control the output and extract the contents of the loaContent structure. The final part of the command decodes the content using the base64 utility, and sends the output to a PDF file.

```
aws directconnect describe-loa \
    --connection-id {{dxcon-fh6ayh1d}} \
    --query {{loa.loaContent}} \
    --output {{text}} {{|}} {{base64}} --decode {{>}} {{myLoaCfa.pdf}}
```
This command produces no output. The decoded content is written to the file myLoaCfa.pdf.
For more information, see [Download the Direct Connect LOA-CFA](https://docs.aws.amazon.com/directconnect/latest/UserGuide/download-loa-cfa.html) in the *AWS Direct Connect User Guide*.
Example 2: To describe your LOA-CFA for a connection (Windows)
The following describe-loa example describes your LOA-CFA for connection dxcon-fh6ayh1d on a Windows computer. The previous example requires the use of the base64 utility to decode the output, but on Windows you can use certutil instead. The first command uses the --output and --query parameters to control the output and extract the contents of the loaContent structure to a file called myLoaCfa.base64.

```
aws directconnect describe-loa {{^}}
    --connection-id {{dxcon-fh6ayh1d}} {{^}}
    --query {{loa.loaContent}} {{^}}
    --output {{text}} {{>}} {{myLoaCfa.base64}}
```
This command produces no output. The output is redirected to myLoaCfa.base64.
The second command uses the certutil utility to decode the file and send the output to a PDF file.
