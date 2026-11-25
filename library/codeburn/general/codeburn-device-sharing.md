---
title: "Device Sharing"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/device-sharing
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Device Sharing."
relates_to:
---

# Device Sharing

> Source: https://codeburn.app/docs/device-sharing · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Device Sharing.

One total across every machine you code on, without a server.

## Pair Two Devices

On the device whose usage you want to include, start sharing:

```
codeburn share                   # discoverable on your network
codeburn share --pair            # also print a PIN for manual pairing
codeburn share --always          # stay up until Ctrl+C
codeburn share status            # sharing on/off, name, port, paired peers
```

Then add it once from the device you read totals on:

```
codeburn devices add             # find nearby devices and pair
codeburn devices add 192.168.1.20:7777 --pin 123456
codeburn devices                 # combined totals by machine
codeburn devices scan            # list what is discoverable
codeburn devices rm <name>       # forget a device
```

| Flag | Description |
| --- | --- |
| --port <number> | Port to listen on (default 7777) |
| --pair | Open a one-time pairing window and print a PIN |
| --always | Keep sharing until stopped; the default stops after 10 minutes idle |
| --format <format> | text or json, supported for share status only |

## devices

| Action | Description |
| --- | --- |
| codeburn devices | Combined usage totals across paired devices |
| scan | List discoverable devices, with a pairing code or [paired] |
| add | Discover nearby devices and pair interactively |
| add <host> --pin <pin> | Pair manually when discovery is blocked |
| rm <name> | Remove a paired device by name or host:port |

| Flag | Description |
| --- | --- |
| --pin <pin> | Pairing PIN shown on the device you are adding |
| -p, --period <period> | Period for combined totals (default month) |
| --port <number> | Default port when adding a device (default 7777) |
| --format <format> | text or json; JSON is for the read-only listing and scan |

## identity

```
codeburn identity                # this device's name and fingerprint
codeburn identity --format json
```

Each device generates a keypair and certificate on first use. The fingerprint is how a peer is recognized after pairing, and it is what the pairing code is derived from.

## How Pairing Is Secured

- Transport is HTTPS with a per-device self-signed certificate; clients pin the peer's fingerprint.
- The sharing server requests the client certificate, so both ends are authenticated (mutual TLS). Unpaired clients are rejected.
- Discovery is mDNS on the local network. There is no cloud relay and no account.
- Pairing is confirmed either by a PIN (--pair) or by matching a short code shown on both devices.
- Shared payloads are sanitized first: project names and per-session detail are stripped. Aggregate totals plus model, tool, task, subagent, skill, and MCP-server usage travel.

## Combined Scope

Once devices are paired, codeburn status can fold peers into one payload:

```
codeburn status --format menubar-json --scope combined
```

Combined scope reports unfiltered usage, so it cannot be combined with--provider, --project, --exclude,--days, or a Claude config source. Pulling peers is best-effort: if a device is asleep or unreachable, the local payload is still returned without the combined block.

## Desktop App and Menu Bar

The desktop app's Scope setting (Settings → Scope) is the same switch. _Local_ shows this machine only; _Combined_ aggregates every paired device, exactly like the menu bar. Because combined data is unfiltered, selecting Combined resets the provider filter to _All providers_.
