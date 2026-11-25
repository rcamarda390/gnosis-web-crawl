---
title: "Direct Connect examples using AWS CLI: describe-interconnect-loa"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Direct Connect examples using AWS CLI: describe-interconnect-loa."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-19.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-direct-connect-code-examples-21.md
---

# Direct Connect examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_direct-connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Direct Connect examples using AWS CLI: describe-interconnect-loa.

## describe-interconnect-loa

<a name="direct-connect_DescribeInterconnectLoa_cli_topic"></a>

The following code example shows how to use describe-interconnect-loa.

AWS CLI
Example 1: To describe your LOA-CFA for an interconnect (Linux and macOS)
The following describe-interconnect-loa example describes your LOA-CFA for interconnect dxcon-fh6ayh1d. The contents of the LOA-CFA are base64-encoded. This command uses the --output and --query parameters to control the output and extract the contents of the loaContent structure. The final part of the command decodes the content using the base64 utility, and sends the output to a PDF file.

```
aws directconnect describe-interconnect-loa \
    --interconnect-id {{dxcon-fh6ayh1d}} \
    --query {{loa.loaContent}} \
    --output {{text}} {{|}} {{base64}} --decode {{>}} {{myLoaCfa.pdf}}
```
This command produces no output. The decoded content is written to the file.
For more information, see [Download the Direct Connect LOA-CFA](https://docs.aws.amazon.com/directconnect/latest/UserGuide/download-loa-cfa.html) in the *AWS Direct Connect User Guide*.
Example 2: To describe your LOA-CFA for an interconnect (Windows)
The following describe-interconnect-loa example describes your LOA-CFA for interconnect dxcon-fh6ayh1d on a Windows computer. The previous example requires the use of the base64 utility to decode the output, but on Windows you can use certutil instead. The first command uses the --output and --query parameters to control the output and extract the contents of the loaContent structure to a file called myLoaCfa.base64.

```
aws directconnect describe-interconnect-loa {{^}}
    --interconnect-id {{dxcon-fh6ayh1d}} {{^}}
    --query {{loa.loaContent}} {{^}}
    --output {{text}} {{>}} {{myLoaCfa.base64}}
```
This command produces no output. Its output is redirected to myLoaCfa.base64.
The second command uses the certutil utility to decode the file and send the output to a PDF file.

## describe-interconnect-loa (cont. 1)

```
certutil -decode myLoaCfa.base64 myLoaCfa.pdf
```
For more information, see [Download the Direct Connect LOA-CFA](https://docs.aws.amazon.com/directconnect/latest/UserGuide/download-loa-cfa.html) in the *AWS Direct Connect User Guide*.
For more information about controlling AWS CLI output, see [Controlling command output in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-output.md) in the *AWS Command Line Interface User Guide*.
+  For API details, see [DescribeInterconnectLoa](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/describe-interconnect-loa.html) in *AWS CLI Command Reference*.

## describe-interconnects

<a name="direct-connect_DescribeInterconnects_cli_topic"></a>

The following code example shows how to use describe-interconnects.

AWS CLI
To list interconnects
The following describe-interconnects example lists the interconnects owned by your AWS account.

```
aws directconnect describe-interconnects
```
Output:

```
{
    "interconnects": [
        {
            "region": "us-west-2",
            "bandwidth": "1Gbps",
            "location": "TIVIT",
            "interconnectName": "1G Interconnect to AWS",
            "interconnectId": "dxcon-fgktov66",
            "interconnectState": "down"
        }
    ]
}
```
For more information, see [Direct Connect dedicated and hosted connections](https://docs.aws.amazon.com/directconnect/latest/UserGuide/WorkingWithConnections.html) in the *AWS Direct Connect User Guide*.
+  For API details, see [DescribeInterconnects](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directconnect/describe-interconnects.html) in *AWS CLI Command Reference*.

## describe-lags

<a name="direct-connect_DescribeLags_cli_topic"></a>

The following code example shows how to use describe-lags.

AWS CLI
To describe your LAGs
The following describe-lags example describes all of your LAGs for the current region.

```
aws directconnect describe-lags
```
Output:
