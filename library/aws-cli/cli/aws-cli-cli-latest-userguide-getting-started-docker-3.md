---
title: "Running the official Amazon ECR Public or Docker images for the AWS CLI: Share host files, credentials, environment vari"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-docker.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Running the official Amazon ECR Public or Docker images for the AWS CLI: Share host files, credentials, environment vari."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-docker.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-docker-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-getting-started-docker-4.md
---

# Running the official Amazon ECR Public or Docker images for the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-docker.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Running the official Amazon ECR Public or Docker images for the AWS CLI: Share host files, credentials, environment vari.

## Share host files, credentials, environment variables, and configuration

<a name="cliv2-docker-share-files"></a>

Because the AWS CLI version 2 is run in a container, by default the CLI can't access the host file system, which includes configuration and credentials. To share the host file system, credentials, and configuration to the container, mount the host system’s ~/.aws directory to the container at /root/.aws with the -v flag to the docker run command. This allows the AWS CLI version 2 running in the container to locate host file information.

#### [ Amazon ECR Public ]

Linux and macOS

```
$ docker run --rm -it -v ~/.aws:/root/.aws public.ecr.aws/aws-cli/aws-cli {{command}}
```

Windows Command Prompt

```
$ docker run --rm -it -v %userprofile%\.aws:/root/.aws public.ecr.aws/aws-cli/aws-cli {{command}}
```

Windows PowerShell

```
C:\> docker run --rm -it -v $env:userprofile\.aws:/root/.aws  public.ecr.aws/aws-cli/aws-cli {{command}}
```

#### [ Docker Hub ]

Linux and macOS

```
$ docker run --rm -it -v ~/.aws:/root/.aws amazon/aws-cli {{command}}
```

Windows Command Prompt

```
$ docker run --rm -it -v %userprofile%\.aws:/root/.aws amazon/aws-cli {{command}}
```

Windows PowerShell

```
C:\> docker run --rm -it -v $env:userprofile\.aws:/root/.aws  amazon/aws-cli {{command}}
```

For more information about the -v flag and mounting, see the [Docker reference guide](https://docs.docker.com/storage/volumes/).

Note
For information on config and credentials files, see [Configuration and credential file settings in the AWS CLI](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-configure-files.md).

## Example 1: Providing credentials and configuration

<a name="cliv2-docker-share-files-config"></a>

In this example, we're providing host credentials and configuration when running the s3 ls command to list your buckets in Amazon Simple Storage Service (Amazon S3). The below examples use the default location for AWS CLI credentials and configuration files, to use a different location, change the file path.

#### [ Amazon ECR Public ]

Linux and macOS

```
$ docker run --rm -it -v {{~/.aws:/root/.aws}} public.ecr.aws/aws-cli/aws-cli s3 ls
2020-03-25 00:30:48 aws-cli-docker-demo
```

Windows Command Prompt

```
$ docker run --rm -it -v {{%userprofile%\.aws:/root/.aws}} public.ecr.aws/aws-cli/aws-cli s3 ls
2020-03-25 00:30:48 aws-cli-docker-demo
```

Windows PowerShell

```
C:\> docker run --rm -it -v {{$env:userprofile\.aws:/root/.aws}} public.ecr.aws/aws-cli/aws-cli s3 ls
```

#### [ Docker Hub ]

Linux and macOS

```
$ docker run --rm -it -v {{~/.aws:/root/.aws}} amazon/aws-cli s3 ls
2020-03-25 00:30:48 aws-cli-docker-demo
```

Windows Command Prompt

```
$ docker run --rm -it -v {{%userprofile%\.aws:/root/.aws}} amazon/aws-cli s3 ls
2020-03-25 00:30:48 aws-cli-docker-demo
```

Windows PowerShell

```
C:\> docker run --rm -it -v {{$env:userprofile\.aws:/root/.aws}} amazon/aws-cli s3 ls
```

You can call specific system's environment variables using the -e flag. To use an environment variable, call it by name.

#### [ Amazon ECR Public ]

Linux and macOS

```
$ docker run --rm -it -v ~/.aws:/root/.aws {{-e ENVVAR_NAME}} public.ecr.aws/aws-cli/aws-cli s3 ls
2020-03-25 00:30:48 aws-cli-docker-demo
```

Windows Command Prompt

```
$ docker run --rm -it -v %userprofile%\.aws:/root/.aws {{-e ENVVAR_NAME}} public.ecr.aws/aws-cli/aws-cli s3 ls
2020-03-25 00:30:48 aws-cli-docker-demo
```

Windows PowerShell

```
C:\> docker run --rm -it -v $env:userprofile\.aws:/root/.aws {{-e ENVVAR_NAME}} public.ecr.aws/aws-cli/aws-cli s3 ls
```

#### [ Docker Hub ]

Linux and macOS

## Example 1: Providing credentials and configuration (cont. 1)

```
$ docker run --rm -it -v ~/.aws:/root/.aws {{-e ENVVAR_NAME}} amazon/aws-cli s3 ls
2020-03-25 00:30:48 aws-cli-docker-demo
```

Windows Command Prompt

```
$ docker run --rm -it -v %userprofile%\.aws:/root/.aws {{-e ENVVAR_NAME}} amazon/aws-cli s3 ls
2020-03-25 00:30:48 aws-cli-docker-demo
```

Windows PowerShell

```
C:\> docker run --rm -it -v $env:userprofile\.aws:/root/.aws {{-e ENVVAR_NAME}} amazon/aws-cli s3 ls
```
