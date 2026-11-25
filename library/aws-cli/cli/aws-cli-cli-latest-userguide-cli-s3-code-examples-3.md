---
title: "Amazon S3 examples using AWS CLI: cp (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon S3 examples using AWS CLI: cp (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-s3-code-examples-4.md
---

# Amazon S3 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_s3_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon S3 examples using AWS CLI: cp (cont. 1).

## cp (cont. 1)

```
aws s3 cp {{s3://amzn-s3-demo-bucket}} {{.}} \
    --recursive
```
Output:

```
download: s3://amzn-s3-demo-bucket/test1.txt to test1.txt
download: s3://amzn-s3-demo-bucket/test2.txt to test2.txt
```
Example 7: To recursively copy local files to S3
The following cp example recursively copies all files under a specified directory to a specified bucket and prefix when passed with the parameter --recursive, while excluding some files by using an --exclude parameter. In this example, the directory myDir has the files test1.txt and test2.jpg.

```
aws s3 cp {{myDir}} {{s3://amzn-s3-demo-bucket/}} \
    --recursive \
    --exclude {{"*.jpg"}}
```
Output:

```
upload: myDir/test1.txt to s3://amzn-s3-demo-bucket/test1.txt
```
Example 8: To recursively copy S3 objects to another bucket
The following cp example recursively copies all objects under a specified bucket to another bucket when passed with the parameter --recursive, while excluding some objects by using an --exclude parameter. In this example, the bucket amzn-s3-demo-bucket has the objects test1.txt and another/test1.txt.

```
aws s3 cp {{s3://amzn-s3-demo-bucket/}} {{s3://amzn-s3-demo-bucket2/}} \
    --recursive \
    --exclude {{"another/*"}}
```
Output:

```
copy: s3://amzn-s3-demo-bucket/test1.txt to s3://amzn-s3-demo-bucket2/test1.txt
```
You can combine --exclude and --include options to copy only objects that match a pattern, excluding all others.

```
aws s3 cp {{s3://amzn-s3-demo-bucket/logs/}} {{s3://amzn-s3-demo-bucket2/logs/}} \
    --recursive \
    --exclude {{"*"}} \
    --include {{"*.log"}}
```
Output:

```
copy: s3://amzn-s3-demo-bucket/logs/test/test.log to s3://amzn-s3-demo-bucket2/logs/test/test.log
copy: s3://amzn-s3-demo-bucket/logs/test3.log to s3://amzn-s3-demo-bucket2/logs/test3.log
```
Example 9: To set the Access Control List (ACL) while copying an S3 object
The following cp example copies a single object to a specified bucket and key while setting the ACL to public-read-write.

## cp (cont. 2)

```
aws s3 cp {{s3://amzn-s3-demo-bucket/test.txt}} {{s3://amzn-s3-demo-bucket/test2.txt}} \
    --acl {{public-read-write}}
```
Output:

```
copy: s3://amzn-s3-demo-bucket/test.txt to s3://amzn-s3-demo-bucket/test2.txt
```
Note that if you're using the --acl option, ensure that any associated IAM policies include the "s3:PutObjectAcl" action.

```
aws iam get-user-policy \
    --user-name {{myuser}} \
    --policy-name {{mypolicy}}
```
Output:

```
{
    "UserName": "myuser",
    "PolicyName": "mypolicy",
    "PolicyDocument": {
        "Version":"2012-10-17",
        "Statement": [
            {
                "Action": [
                    "s3:PutObject",
                    "s3:PutObjectAcl"
                ],
                "Resource": [
                    "arn:aws:s3:::amzn-s3-demo-bucket/*"
                ],
                "Effect": "Allow",
                "Sid": "Stmt1234567891234"
            }
        ]
    }
}
```
Example 10: To grant permissions for an S3 object
The following cp example uses the --grants option to grant read access to all users identified by URI and full control to a specific user identified by their Canonical ID.

```
aws s3 cp {{file.txt}} {{s3://amzn-s3-demo-bucket/}} \
    --grants {{read=uri=http://acs.amazonaws.com/groups/global/AllUsers}} {{full=id=79a59df900b949e55d96a1e698fbacedfd6e09d98eacf8f8d5218e7cd47ef2be}}
```
Output:

```
upload: file.txt to s3://amzn-s3-demo-bucket/file.txt
```
Example 11: To upload a local file stream to S3
The following cp example uploads a local file stream from standard input to a specified bucket and key.
