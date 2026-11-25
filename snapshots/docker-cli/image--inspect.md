# docker image inspect

Description: Display detailed information on one or more images.

Usage: `docker image inspect [OPTIONS] IMAGE [IMAGE...]`

## Description

Display detailed information on one or more images.

## Options

| Option | Default | Description |
| --- | --- | --- |
| `-f, --format` |  | Format output using a custom template: 'json' prints in JSON format; 'TEMPLATE' prints output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates |
| `--platform` |  | API 1.49+. Inspect a specific platform of the multi-platform image. If the image or the server is not multi-platform capable, the command will error out if the platform does not match. Explicit platform format: `os[/arch[/variant]]` (e.g. linux/amd64) |

## Examples

```console
$ docker image inspect --format '{{.Os}}/{{.Architecture}}' imported:latest
linux/amd64
```
