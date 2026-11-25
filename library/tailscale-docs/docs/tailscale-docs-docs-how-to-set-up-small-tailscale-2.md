---
title: "Smaller binaries for embedded devices: Step 3: Compressing Tailscale"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/set-up-small-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Smaller binaries for embedded devices: Step 3: Compressing Tailscale."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-set-up-small-tailscale.md
---

# Smaller binaries for embedded devices

> Source: https://tailscale.com/docs/how-to/set-up-small-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Smaller binaries for embedded devices: Step 3: Compressing Tailscale.

## Step 3: Compressing Tailscale

In cases where disk space is a premium, one of the more effective options is to
use compression. There's a class of tools called "packers", which compress a
binary on-disk and restore the original uncompressed version of the binary
when it is run.

Using a packer can be dangerous! These tools fundamentally change how a
binary interacts with the operating system in ways that can reduce that
binary's security. It's beyond the scope of this guide to go into the full
details, but as a specific example, most packers require that [W^X protection][xt-wikipedia-write-or-execute] be turned off or an executable temporary directory to
function.

> Note:
>
> Also, some antivirus software will treat packed binaries as malicious, since this
> technique is often used by malware to obfuscate what it's doing.

In the case where it's necessary, though, the resulting space savings can be
impressive. Perhaps the most well-known packer is [UPX][xt-upx], and it can be
used to compress the Tailscale combined binary that we built above.

```shell
go build -o tailscale.combined -tags ts_include_cli -ldflags="-s -w" ./cmd/tailscaled
```

Use the du command to check the compiled binary size:

```shell
du -hs tailscale.combined
```

For example, this returned the following size:

```shell
 18M    tailscale.combined
```

Next use the upx command:

```shell
upx --lzma --best ./tailscale.combined
```

Use the du command to check the compiled binary size:

```shell
du -hs tailscale.combined
```

For example, this returned the following compressed size:

```shell
 4.5M   tailscale.combined
```

After UPX compression, we've reduced the size of the (combined) Tailscale
binary from the original size of 23MiB down to only 4.5MiB, about 20% of the
original size!

[co-download]: /download

[xt-gh-tailscale-repo]: https://github.com/tailscale/tailscale

[xt-upx]: https://upx.github.io

[xt-wikipedia-write-or-execute]: https://en.wikipedia.org/wiki/W%5EX
