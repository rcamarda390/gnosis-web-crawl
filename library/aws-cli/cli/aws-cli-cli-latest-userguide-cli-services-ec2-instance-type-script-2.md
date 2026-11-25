---
title: "Change an Amazon EC2 instance type with a bash script in the AWS CLI: Files"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-instance-type-script.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Change an Amazon EC2 instance type with a bash script in the AWS CLI: Files."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-services-ec2-instance-type-script.md
---

# Change an Amazon EC2 instance type with a bash script in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-ec2-instance-type-script.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Change an Amazon EC2 instance type with a bash script in the AWS CLI: Files.

## Files

<a name="cli-services-ec2-instance-type-script-files.title"></a>

change_ec2_instance_type.sh
The main script file contains the change_ec2_instance_type() function that performs the following tasks:
+ Verifies that the specified Amazon EC2 instance exists.
+ Unless -f is selected, warns the user before stopping the instance.
+ Changes the instance type
+ If you set -r, restarts the instance and confirms that the instance is running
View the code for [change\_ec2\_instance\_type.sh](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/aws-cli/bash-linux/ec2/change-ec2-instance-type/change_ec2_instance_type.sh) on *GitHub*.

test_change_ec2_instance_type.sh
The file test_change_ec2_instance_type.sh script tests the various code paths for the change_ec2_instance_type function. If all steps in the test script work correctly, the test script removes all resources that it created.
You can run the test script with the following parameters:
+ -v - *(switch)* The each test shows a pass/failure status as they run. By default, the tests runs silently and the output includes only the final overall pass/failure status.
+ -i - *(switch)* The script pauses after each test to enable you to browse the intermediate results of each step. Enables you to examine the current status of the instance using the Amazon EC2 console. The script proceeds to the next step after you press *ENTER* at the prompt.
View the code for [test\_change\_ec2\_instance\_type.sh](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/aws-cli/bash-linux/ec2/change-ec2-instance-type/test_change_ec2_instance_type.sh) on *GitHub*.

awsdocs_general.sh
The script file awsdocs_general.sh holds general purpose functions used across advanced examples for the AWS CLI.
View the code for [awsdocs\_general.sh](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/aws-cli/bash-linux/ec2/change-ec2-instance-type/awsdocs_general.sh) on *GitHub*.

## References

<a name="cli-services-ec2-instance-type-script-references"></a>

AWS CLI reference:
+ [aws ec2](https://docs.aws.amazon.com/cli/v1/reference/ec2/index.html)
+ [aws ec2 describe-instances](https://docs.aws.amazon.com/cli/v1/reference/ec2/describe-instances.html)
+ [aws ec2 modify-instance-attribute](https://docs.aws.amazon.com/cli/v1/reference/ec2/modify-instance-attribute.html)
+ [aws ec2 start-instances](https://docs.aws.amazon.com/cli/v1/reference/ec2/start-instances.html)
+ [aws ec2 stop-instances](https://docs.aws.amazon.com/cli/v1/reference/ec2/stop-instances.html)
+ [aws ec2 wait instance-running](https://docs.aws.amazon.com/cli/v1/reference/ec2/wait/instance-running.html)
+ [aws ec2 wait instance-stopped](https://docs.aws.amazon.com/cli/v1/reference/ec2/wait/instance-stopped.html)

Other reference:
+ [Amazon Elastic Compute Cloud Documentation](https://docs.aws.amazon.com/ec2/)
+ To view and contribute to AWS SDK and AWS CLI code examples, see the [AWS Code Examples Repository](https://github.com/awsdocs/aws-doc-sdk-examples/) on *GitHub*.
