---
title: "docker container run: Restart policies (--restart)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/run
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container run: Restart policies (--restart)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-run.md
  - by-subject/docker-cli/general/docker-cli-container-run-13.md
  - by-subject/docker-cli/general/docker-cli-container-run-15.md
---

# docker container run

> Source: https://docs.docker.com/reference/cli/docker/container/run · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container run: Restart policies (--restart).

## Restart policies (--restart)

Use the --restart flag to specify a container's _restart policy_. A restart
policy controls whether the Docker daemon restarts a container after exit.
Docker supports the following restart policies:

| Flag | Description |
| --- | --- |
| no | Don't automatically restart the container. (Default) |
| on-failure[:max-retries] | Restart the container if it exits due to an error, which manifests as a non-zero exit code. Optionally, limit the number of times the Docker daemon attempts to restart the container using the :max-retries option. The on-failure policy only prompts a restart if the container exits with a failure. It doesn't restart the container if the daemon restarts. |
| always | Always restart the container if it stops. If it's manually stopped, it's restarted only when Docker daemon restarts or the container itself is manually restarted. |
| unless-stopped | Similar to always, except that when the container is stopped (manually or otherwise), it isn't restarted even after Docker daemon restarts. |

```console
$ docker run --restart=always redis
```

This runs the redis container with a restart policy of always.
If the container exits, Docker restarts it.

When a restart policy is active on a container, it shows as either Up or
Restarting in
docker ps. It can also be useful to use
docker events to see the restart policy in effect.

An increasing delay (double the previous delay, starting at 100 milliseconds)
is added before each restart to prevent flooding the server. This means the
daemon waits for 100 ms, then 200 ms, 400, 800, 1600, and so on until either
the on-failure limit, the maximum delay of 1 minute is hit, or when you
docker stop or docker rm -f the container.

If a container is successfully restarted (the container is started and runs
for at least 10 seconds), the delay is reset to its default value of 100 ms.

#### Specify a limit for restart attempts

## Restart policies (--restart) (cont. 1)

You can specify the maximum amount of times Docker attempts to restart the
container when using the on-failure policy. By default, Docker never stops
attempting to restart the container.

The following example runs the redis container with a restart policy of
on-failure and a maximum restart count of 10.

```console
$ docker run --restart=on-failure:10 redis
```

If the redis container exits with a non-zero exit status more than 10 times
in a row, Docker stops trying to restart the container. Providing a maximum
restart limit is only valid for the on-failure policy.

#### Inspect container restarts

The number of (attempted) restarts for a container can be obtained using the
docker inspect command. For example, to get the number of
restarts for container "my-container";

```console
$ docker inspect -f "{{ .RestartCount }}" my-container
2
```

Or, to get the last time the container was (re)started;

```console
$ docker inspect -f "{{ .State.StartedAt }}" my-container
2015-03-04T23:47:07.691840179Z
```

Combining --restart (restart policy) with the --rm (clean up) flag results
in an error. On container restart, attached clients are disconnected.
