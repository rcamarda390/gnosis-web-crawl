---
title: "Use ufw to lock down an Ubuntu server: Step 5: Restrict all other traffic"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/secure-ubuntu-server-with-ufw.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Use ufw to lock down an Ubuntu server: Step 5: Restrict all other traffic."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-secure-ubuntu-server-with-ufw.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-secure-ubuntu-server-with-ufw-3.md
---

# Use ufw to lock down an Ubuntu server

> Source: https://tailscale.com/docs/how-to/secure-ubuntu-server-with-ufw.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use ufw to lock down an Ubuntu server: Step 5: Restrict all other traffic.

## Step 5: Restrict all other traffic

Next, we'll set up rules to reject all incoming non-Tailscale traffic, and allow all outgoing
traffic by default.

```shell
sudo ufw default deny incoming
sudo ufw default allow outgoing
```

Now that we've set these defaults check your existing firewall rules you might
need to keep.

```shell
sudo ufw status verbose
```

The output might display a list of firewall rules, like this:

```shell
To                          Action      From
--                          ------      ----
22/tcp                      ALLOW IN    Anywhere
80/tcp                      ALLOW IN    Anywhere
443/tcp                     ALLOW IN    Anywhere
Anywhere on tailscale0      ALLOW IN    Anywhere
22/tcp (v6)                 ALLOW IN    Anywhere (v6)
80/tcp (v6)                 ALLOW IN    Anywhere (v6)
443/tcp (v6)                ALLOW IN    Anywhere (v6)
Anywhere (v6) on tailscale0 ALLOW IN    Anywhere (v6)
```

If the output does not include an Anywhere on tailscale0 rule, you can create one manually:

```shell
sudo ufw allow in on tailscale0
```

All other connections are denied by default and so not listed above. We want to limit this list to the minimum set needed.

To completely lock down your server while retaining SSH access, you could delete
every rule except for the "Anywhere on tailscale0" rule.

For the example above, we'll delete all "22/tcp" rules, which will remove the
ability to SSH over regular connections:

```shell
sudo ufw delete 22/tcp
```

Now, only "Anywhere on tailscale0" remains, meaning SSH can only occur over Tailscale.

```shell
To                          Action      From
--                          ------      ----
80/tcp                      ALLOW       Anywhere
443/tcp                     ALLOW       Anywhere
Anywhere on tailscale0      ALLOW IN    Anywhere
80/tcp (v6)                 ALLOW       Anywhere (v6)
443/tcp (v6)                ALLOW       Anywhere (v6)
Anywhere (v6) on tailscale0 ALLOW IN    Anywhere (v6)
```

## Step 5: Restrict all other traffic (cont. 1)

If you expose a public web service (80/tcp, 443/tcp), you'll want to keep those rules around. For less public services like FTP (21/tcp) or a database, consider connecting devices that rely on those services over Tailscale too.

> Note:
>
> This guide assumes SSH is running on the default port, port 22. If you've changed
> your SSH port, you may need to change these instructions as well.

## Step 6: Restart ufw and SSH

Once you've set up firewall rules to restrict all non-Tailscale connections,
restart ufw and SSH

```shell
sudo ufw reload
sudo service ssh restart
```

Now your server will ignore any SSH requests that don't come from users authenticated
to your private Tailscale network.

## Step 7: Test and verify

Let's make sure that everything is working as expected.

First, let's exit the existing SSH session.

Then, let's try to connect with the public IP address from earlier.

The connection attempt fails and the operation times out.

```shell
ssh <username>@<server host ip>
ssh: connect to host <server host ip> port 22: Operation timed out
```

Now, let's try to SSH in using the Tailscale IP address (starting with 100.x.y.z) from earlier.

```shell
ssh <username>@<copied 100.x.y.z address>
```

Everything now works as expected. Type exit to close the SSH connection again.

This time, quit the Tailscale client on your local machine.

If you try to ssh to the Ubuntu server again, the operation times out and we are no longer able to connect.

```shell
ssh <username>@<copied 100.x.y.z address>
ssh: connect to host <copied 100.x.y.z address> port 22: Operation timed out
```

We've now verified that we can only connect when we're successfully authenticated to the Tailscale client running on our local machine.
