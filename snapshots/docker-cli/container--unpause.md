# docker container unpause

Description: Unpause all processes within one or more containers.

Usage: `docker container unpause CONTAINER [CONTAINER...]`

Aliases: `docker unpause`. An alias is a short or memorable alternative for a longer command.

## Description

The `docker unpause` command un-suspends all processes in the specified containers. On Linux, it does this using the freezer cgroup.

## Examples

```console
$ docker unpause my_container
my_container
```
