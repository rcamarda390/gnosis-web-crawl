# docker container attach

Description: Attach local standard input, output, and error streams to a running container.

Usage: `docker container attach [OPTIONS] CONTAINER`

Aliases: `docker attach`. An alias is a short or memorable alternative for a longer command.

## Description

Use `docker attach` to attach your terminal's standard input, output, and error (or any combination of the three) to a running container using the container's ID or name. This lets you view its output or control it interactively, as though the commands were running directly in your terminal.

Note: The `attach` command displays the output of the container's `ENTRYPOINT` and `CMD` process. This can appear as if the attach command is hung when in fact the process may simply not be writing any output at that time.

You can attach to the same contained process multiple times simultaneously, from different sessions on the Docker host.

To stop a container, use `CTRL-c`. This key sequence sends `SIGKILL` to the container. If `--sig-proxy` is true (the default), `CTRL-c` sends a `SIGINT` to the container. If the container was run with `-i` and `-t`, you can detach from a container and leave it running using the `CTRL-p CTRL-q` key sequence.

Note: A process running as PID 1 inside a container is treated specially by Linux: it ignores any signal with the default action. So, the process doesn't terminate on `SIGINT` or `SIGTERM` unless it's coded to do so.

You can't redirect the standard input of a `docker attach` command while attaching to a TTY-enabled container (using the `-i` and `-t` options).

While a client is connected to container's `stdio` using `docker attach`, Docker uses a ~1MB memory buffer to maximize the throughput of the application. Once this buffer is full, the speed of the API connection is affected, and so this impacts the output process' writing speed. Because of this, it isn't recommended to run performance-critical applications that generate a lot of output in the foreground over a slow client connection. Instead, use the `docker logs` command to get access to the logs.

## Options

| Option | Default | Description |
| --- | --- | --- |
| `--detach-keys` |  | Override the key sequence for detaching a container |
| `--no-stdin` |  | Do not attach STDIN |
| `--sig-proxy` | `true` | Proxy all received signals to the process |

## Examples

### Attach to and detach from a running container

Start an Alpine container running `top` in detached mode, then attach to it:

```console
$ docker run -d --name topdemo alpine top -b

$ docker attach topdemo
```

As the container was started without the `-i`, and `-t` options, signals are forwarded to the attached process, which means that the default `CTRL-p CTRL-q` detach key sequence produces no effect, but pressing `CTRL-c` terminates the container:

```console
$ docker ps -a --filter name=topdemo

CONTAINER ID   IMAGE     COMMAND    CREATED          STATUS                       PORTS     NAMES
96254a235bd6   alpine    "top -b"   44 seconds ago   Exited (130) 8 seconds ago             topdemo
```

Repeating the example with the `-i` and `-t` options set, pressing `CTRL-p CTRL-q` detaches from the container, and the container keeps running in the background:

```console
$ docker run -dit --name topdemo2 alpine /usr/bin/top -b

$ docker attach topdemo2

$ docker ps -a --filter name=topdemo2

CONTAINER ID   IMAGE     COMMAND    CREATED          STATUS          PORTS     NAMES
fde88b83c2c2   alpine    "top -b"   22 seconds ago   Up 21 seconds             topdemo2
```

### Get the exit code of the container's command

The exit code returned by the `bash` process is returned by the `docker attach` command to its caller too:

```console
$ docker run --name test -dit alpine

$ docker attach test
/# exit 13

$ echo $?
13
```

### Override the detach sequence (--detach-keys)

Use the `--detach-keys` option to override the Docker key sequence for detach. This is useful if the Docker default sequence conflicts with key sequence you use for other applications. To override the sequence for an individual container, use `--detach-keys="<sequence>"` with the `docker attach` command. The format of `<sequence>` is either a letter [a-Z], or the `ctrl-` combined with any of the following: `a-z` (a single lowercase alpha character), `@` (at sign), `[` (left bracket), `\\` (two backward slashes), `_` (underscore), `^` (caret). To configure a different default key sequence for all containers, see the Configuration file section of the `docker` reference.
