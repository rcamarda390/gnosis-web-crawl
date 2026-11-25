---
title: "AWS CLI skeletons and input files in the AWS CLI: Generate and import a command skeleton"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-skeleton.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS CLI skeletons and input files in the AWS CLI: Generate and import a command skeleton."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-skeleton.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-skeleton-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-skeleton-5.md
---

# AWS CLI skeletons and input files in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-skeleton.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS CLI skeletons and input files in the AWS CLI: Generate and import a command skeleton.

## Generate and import a command skeleton

<a name="cli-usage-skeleton-generate"></a>

To generate and use a parameter skeleton file

1. Run the command with the --generate-cli-skeleton parameter to produce either JSON or YAML and direct the output to a file to save it.

#### [ JSON ]

   ```BASH
   $ aws ec2 run-instances --generate-cli-skeleton input {{> ec2runinst.json}}
   ```

#### [ YAML ]

   ```BASH
   $ aws ec2 run-instances --generate-cli-skeleton yaml-input {{> ec2runinst.yaml}}
   ```

1. Open the parameter skeleton file in your text editor and remove any of the parameters that you don't need. For example, you might strip the template down to the following. Confirm the file is still valid JSON or YAML after you remove the elements you don't need.

#### [ JSON ]

   ```JSON
   {
       "DryRun": true,
       "ImageId": "",
       "KeyName": "",
       "SecurityGroups": [
           ""
       ],
       "InstanceType": "",
       "Monitoring": {
           "Enabled": true
       }
   }
   ```

#### [ YAML ]

   ```YAML
   DryRun: true
   ImageId: ''
   KeyName: ''
   SecurityGroups:
   - ''
   InstanceType:
   Monitoring:
     Enabled: true
   ```

   In this example, we leave the DryRun parameter set to true to use the Amazon EC2 dry run feature. This feature lets you safely test the command without actually creating or modifying any resources.

1. Fill in the remaining values with values appropriate for your scenario. In this example, we provide the instance type, key name, security group, and identifier of the Amazon Machine Image (AMI) to use. This example assumes the default AWS Region. The AMI ami-dfc39aef is a 64-bit Amazon Linux image hosted in the us-west-2 Region. If you use a different Region, you must [find the correct AMI ID to use](http://aws.amazon.com/amazon-linux-ami/).

#### [ JSON ]

## Generate and import a command skeleton (cont. 1)

   ```JSON
   {
       "DryRun": true,
       "ImageId": "{{ami-dfc39aef}}",
       "KeyName": "{{mykey}}",
       "SecurityGroups": [
           "{{my-sg}}"
       ],
       "InstanceType": "{{t2.micro}}",
       "Monitoring": {
           "Enabled": true
       }
   }
   ```

#### [ YAML ]

   ```YAML
   DryRun: true
   ImageId: '{{ami-dfc39aef}}'
   KeyName: '{{mykey}}'
   SecurityGroups:
   - '{{my-sg}}'
   InstanceType: '{{t2.micro}}'
   Monitoring:
     Enabled: true
   ```

1. Run the command with the completed parameters by passing the completed template file to either the --cli-input-json or --cli-input-yaml parameter by using the file:// prefix. The AWS CLI interprets the path to be relative to your current working directory. The following example the AWS CLI looks for the file in the current working directory.

#### [ JSON ]

   ```BASH
   $ aws ec2 run-instances --cli-input-json file://ec2runinst.json
   ```

   ```NONE
   A client error (DryRunOperation) occurred when calling the RunInstances operation: Request would have succeeded, but DryRun flag is set.
   ```

#### [ YAML ]

   ```BASH
   $ aws ec2 run-instances --cli-input-yaml file://ec2runinst.yaml
   ```

   ```NONE
   A client error (DryRunOperation) occurred when calling the RunInstances operation: Request would have succeeded, but DryRun flag is set.
   ```

   The dry run error indicates that the JSON or YAML is formed correctly and that the parameter values are valid. If other issues are reported in the output, fix them and repeat the previous step until the "Request would have succeeded" message is displayed.

1. Now you can set the DryRun parameter to false to disable dry run.

#### [ JSON ]

   ```JSON
   {
       "DryRun": false,
       "ImageId": "ami-dfc39aef",
       "KeyName": "mykey",
       "SecurityGroups": [
           "my-sg"
       ],
       "InstanceType": "t2.micro",
       "Monitoring": {
           "Enabled": true
       }
   }
   ```

#### [ YAML ]
