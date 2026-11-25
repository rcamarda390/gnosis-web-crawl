# docker container ls

Description: List containers.

Usage: `docker container ls [OPTIONS]`

Aliases: `docker container list`, `docker container ps`, `docker ps`. An alias is a short or memorable alternative for a longer command.

## Description

List containers.

## Options

| Option | Default | Description |
| --- | --- | --- |
| `-a, --all` |  | Show all containers (default shows just running) |
| `-f, --filter` |  | Filter output based on conditions provided |
| `--format` |  | Format output using a custom template: 'table' prints output in table format with column headers (default); 'table TEMPLATE' prints output in table format using the given Go template; 'json' prints in JSON format; 'TEMPLATE' prints output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates |
| `-n, --last` | `-1` | Show n last created containers (includes all states) |
| `-l, --latest` |  | Show the latest created container (includes all states) |
| `--no-trunc` |  | Don't truncate output |
| `-q, --quiet` |  | Only display container IDs |
| `-s, --size` |  | Display total file sizes |

## Examples

### Do not truncate output (--no-trunc)

```console
$ docker ps --no-trunc
```

`docker ps` groups exposed ports into a single range if possible. For example, a container that exposes TCP ports `100, 101, 102` displays `100-102/tcp` in the `PORTS` column.

### Show both running and stopped containers (-a, --all)

The `docker ps` command only shows running containers by default. To see all containers, use the `--all` (or `-a`) flag:

```console
$ docker ps -a
```

### Show disk usage by container (--size)

The `docker ps --size` (or `-s`) command displays two different on-disk sizes for each container:

```console
$ docker ps --size
```

The "size" information shows the amount of data (on disk) that is used for the writable layer of each container. The "virtual size" is the total amount of disk-space used for the read-only image data used by the container and the writable layer.

### Filtering (--filter)

The `--filter` (or `-f`) flag format is a `key=value` pair. If there is more than one filter, then pass multiple flags (e.g. `--filter "foo=bar" --filter "bif=baz"`).

| Filter | Description |
| --- | --- |
| `id` | Container's ID |
| `name` | Container's name |
| `label` | An arbitrary string representing either a key or a key-value pair. Expressed as `<key>` or `<key>=<value>` |
| `exited` | An integer representing the container's exit code. Only useful with `--all`. |
| `status` | One of `created`, `restarting`, `running`, `removing`, `paused`, `exited`, or `dead` |
| `ancestor` | Filters containers which share a given image as an ancestor. Expressed as `<image-name>[:<tag>]`, `<image id>`, or `<image@digest>` |
| `before` or `since` | Filters containers created before or after a given container ID or name |
| `volume` | Filters running containers which have mounted a given volume or bind mount. |
| `network` | Filters running containers connected to a given network. |
| `publish` or `expose` | Filters containers which publish or expose a given port. Expressed as `<port>[/<proto>]` or `<startport-endport>/[<proto>]` |
| `health` | Filters containers based on their healthcheck status. One of `starting`, `healthy`, `unhealthy` or `none`. |
| `isolation` | Windows daemon only. One of `default`, `process`, or `hyperv`. |
| `is-task` | Filters containers that are a "task" for a service. Boolean option (`true` or `false`) |

Label filter: `docker ps --filter "label=color"` matches containers with the `color` label regardless of its value. `docker ps --filter "label=color=blue"` matches containers with the `color` label with the `blue` value.

Name filter: `docker ps --filter "name=nostalgic_stallman"` matches all containers with a name containing that string. Substrings work too, for example `--filter "name=nostalgic"`.

Exited filter: `docker ps -a --filter 'exited=0'` matches containers that exited successfully. `docker ps -a --filter 'exited=137'` matches containers that were killed with `SIGKILL(9)`. Any of these events result in a `137` status: the `init` process of the container is killed manually, `docker kill` kills the container, or the Docker daemon restarts which kills all running containers.

Status filter: `docker ps --filter status=running` and `docker ps --filter status=paused` list containers by status. The possible values are:

| Status | Description |
| --- | --- |
| `created` | A container that has never been started. |
| `running` | A running container, started by either `docker start` or `docker run`. |
| `paused` | A paused container. See `docker pause`. |
| `restarting` | A container which is starting due to the designated restart policy for that container. |
| `exited` | A container which is no longer running. |
| `removing` | A container which is in the process of being removed. See `docker rm`. |
| `dead` | A "defunct" container, only partially removed. `dead` containers cannot be (re)started, only removed. |

Ancestor filter: `docker ps --filter ancestor=ubuntu` matches containers using the latest `ubuntu` image. Use `ancestor=ubuntu:24.04` to match a specific tag. The filter also accepts `image:tag@digest`, a short ID, or a full ID. If you don't specify a tag, the `latest` tag is used.

Create time filters: `docker ps -f before=<container>` shows only containers created before the container with the given ID or name. `docker ps -f since=<container>` shows only containers created since that container.

Volume filter: `docker ps --filter volume=remote-volume` or `docker ps --filter volume=/data` shows containers that mount a specific volume or have a volume mounted at a path.

Network filter: `docker ps --filter network=net1` shows containers connected to a network with the given name or ID.

Publish and expose filters: `docker ps -a --filter publish=80` matches containers with published port 80. `docker ps --filter expose=8000-8080/tcp` matches containers with exposed TCP ports in the range 8000-8080. The default protocol is `tcp` when not specified.

### Format the output (--format)

The formatting option (`--format`) pretty-prints container output using a Go template.

| Placeholder | Description |
| --- | --- |
| `.ID` | Container ID |
| `.Image` | Image ID |
| `.Command` | Quoted command |
| `.CreatedAt` | Time when the container was created. |
| `.RunningFor` | Elapsed time since the container was started. |
| `.Ports` | Exposed ports. |
| `.State` | Container status (for example; "created", "running", "exited"). |
| `.Status` | Container status with details about duration and health-status. |
| `.HealthStatus` | Container health status ("starting", "healthy", "unhealthy"; empty when unavailable). |
| `.Size` | Container disk size. |
| `.Names` | Container names. |
| `.Labels` | All labels assigned to the container. |
| `.Label` | Value of a specific label for this container. For example `{{.Label "com.docker.swarm.cpu"}}` |
| `.Mounts` | Names of the volumes mounted in this container. |
| `.Networks` | Names of the networks attached to this container. |

When using the `--format` option, the `ps` command will either output the data exactly as the template declares or, when using the `table` directive, includes column headers as well.

```console
$ docker ps --format "{{.ID}}: {{.Command}}"

a87ecb4f327c: /bin/sh -c #(nop) MA
01946d9d34d8: /bin/sh -c #(nop) MA
c1d3b0166030: /bin/sh -c yum -y up
41d50ecd2f57: /bin/sh -c #(nop) MA
```

```console
$ docker ps --format "table {{.ID}}\t{{.Labels}}"
```

To list all running containers in JSON format, use the `json` directive:

```console
$ docker ps --format json
```
