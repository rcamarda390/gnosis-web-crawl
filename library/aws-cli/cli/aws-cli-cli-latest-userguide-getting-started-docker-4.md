---
title: "Running the official Amazon ECR Public or Docker images for the AWS CLI: Example 2: Downloading an Amazon S3 file to you"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-docker.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Running the official Amazon ECR Public or Docker images for the AWS CLI: Example 2: Downloading an Amazon S3 file to you."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-docker.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-docker-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-docker-5.md
---

# Running the official Amazon ECR Public or Docker images for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-docker.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Running the official Amazon ECR Public or Docker images for the AWS CLI: Example 2: Downloading an Amazon S3 file to you.

## Example 2: Downloading an Amazon S3 file to your host system

<a name="cliv2-docker-share-files-s3"></a>

For some AWS CLI version 2 commands, you can read files from the host system in the container or write files from the container to the host system.

In this example, we download the S3 object s3://aws-cli-docker-demo/hello to your local file system by mounting the current working directory to the container's /aws directory. By downloading the hello object to the container's /aws directory, the file is saved to the host system’s current working directory also.

#### [ Amazon ECR Public ]

Linux and macOS

```
$ docker run --rm -it -v ~/.aws:/root/.aws -v $(pwd):/aws public.ecr.aws/aws-cli/aws-cli s3 cp s3://aws-cli-docker-demo/hello .
download: s3://aws-cli-docker-demo/hello to ./hello
```

Windows Command Prompt

```
$ docker run --rm -it -v %userprofile%\.aws:/root/.aws -v %cd%:/aws public.ecr.aws/aws-cli/aws-cli s3 cp s3://aws-cli-docker-demo/hello .
download: s3://aws-cli-docker-demo/hello to ./hello
```

Windows PowerShell

```
C:\> docker run --rm -it -v $env:userprofile\.aws:/root/.aws -v $pwd\aws:/aws public.ecr.aws/aws-cli/aws-cli s3 cp s3://aws-cli-docker-demo/hello .
```

#### [ Docker Hub ]

Linux and macOS

```
$ docker run --rm -it -v ~/.aws:/root/.aws -v $(pwd):/aws amazon/aws-cli s3 cp s3://aws-cli-docker-demo/hello .
download: s3://aws-cli-docker-demo/hello to ./hello
```

Windows Command Prompt

```
$ docker run --rm -it -v %userprofile%\.aws:/root/.aws -v %cd%:/aws amazon/aws-cli s3 cp s3://aws-cli-docker-demo/hello .
download: s3://aws-cli-docker-demo/hello to ./hello
```

Windows PowerShell

```
C:\> docker run --rm -it -v $env:userprofile\.aws:/root/.aws -v $pwd\aws:/aws amazon/aws-cli s3 cp s3://aws-cli-docker-demo/hello .
```

To confirm the downloaded file exists in the local file system, run the following.

Linux and macOS

```
$ cat hello
Hello from Docker!
```

Windows PowerShell

```
$ type hello
Hello from Docker!
```

## Example 3: Using your AWS\_PROFILE environment variable

<a name="cliv2-docker-share-files-envvars"></a>

You can call specific system's environment variables using the -e flag. Call each environment variable you'd like to use. In this example, we're providing host credentials, configuration, and the {{AWS\_PROFILE}} environment variable when running the s3 ls command to list your buckets in Amazon Simple Storage Service (Amazon S3).

#### [ Amazon ECR Public ]

Linux and macOS

```
$ docker run --rm -it -v ~/.aws:/root/.aws {{-e AWS_PROFILE}} public.ecr.aws/aws-cli/aws-cli s3 ls
2020-03-25 00:30:48 aws-cli-docker-demo
```

Windows Command Prompt

```
$ docker run --rm -it -v %userprofile%\.aws:/root/.aws {{-e AWS_PROFILE}} public.ecr.aws/aws-cli/aws-cli s3 ls
2020-03-25 00:30:48 aws-cli-docker-demo
```

Windows PowerShell

```
C:\> docker run --rm -it -v $env:userprofile\.aws:/root/.aws {{-e AWS_PROFILE}} public.ecr.aws/aws-cli/aws-cli s3 ls
```

#### [ Docker Hub ]

Linux and macOS

```
$ docker run --rm -it -v ~/.aws:/root/.aws {{-e AWS_PROFILE}} amazon/aws-cli s3 ls
2020-03-25 00:30:48 aws-cli-docker-demo
```

Windows Command Prompt

```
$ docker run --rm -it -v %userprofile%\.aws:/root/.aws {{-e AWS_PROFILE}} amazon/aws-cli s3 ls
2020-03-25 00:30:48 aws-cli-docker-demo
```

Windows PowerShell

```
C:\> docker run --rm -it -v $env:userprofile\.aws:/root/.aws {{-e AWS_PROFILE}} amazon/aws-cli s3 ls
```
