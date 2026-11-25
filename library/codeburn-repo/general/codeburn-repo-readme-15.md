---
title: "codeburn-repo README: Telemetry (cont. 2)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use codeburn-repo README: Telemetry (cont. 2)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-readme.md
  - by-subject/codeburn-repo/general/codeburn-repo-readme-14.md
---

# codeburn-repo README

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/README.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use codeburn-repo README: Telemetry (cont. 2).

## Telemetry (cont. 2)

| Event | Fields |
|-------|--------|
| app_open, app_close | Session length in whole minutes |
| section_view | Which section you opened (overview, spend, …) |
| cold_start | Milliseconds to the first painted overview, and whether it timed out |
| cli_error | Error kind, the command name, how long it ran as a range (<1s to 120s+), the exit code or signal, a reason label (lock-busy, oom, eacces, enoent, network, parse, shutdown, serve, other) picked on your machine from the error text, which is never sent, and the provider when the read was for one provider. Capped at 20 per kind per day |
| provider_read_fail | A provider whose data could not be read: its name, the stage (locate or parse) and the error kind (eacces, busy, enoent, malformed, error). Once a day per provider, stage and kind |
| update_result | How a one-click update went: the version before and after, and ok, download_fail, verify_fail or install_fail. Also sent by the macOS menu bar app and the Windows tray |
| optimize_apply | The finding id you took a fix for (unused-mcp, claude-md-too-long, …) and the fix type |
| plan_set | Provider and plan preset id |
| export | Format (csv or json) and provider |
| compare_view | The two model names being compared |
| settings_change | Setting name and its new boolean or enum value |

Never collected: prompts, code, file contents, file or folder names, project names, branch names,
working directories, session titles, PR links, API keys, exact dollar amounts, exact counts, clock
times, or IP-based location beyond the country.
The names of the models, tools, skills and MCP servers you use are collected, as the table above
sets out, and a whitelist sanitizer drops anything that is not a short string, a finite number or a
boolean before it leaves the machine.

To turn it off: press Decline on the Windows tray's notice, or open Settings > Privacy & data
and switch Anonymous telemetry off.

</details>

## License

MIT.

CodeBurn is an AgentSeal open-source project and is not affiliated with CodeBurn Bt. or codeburn.hu.

## Credits

Pricing data from [LiteLLM](https://github.com/BerriAI/litellm). Exchange rates from [Frankfurter](https://www.frankfurter.app/).

Built by [AgentSeal](https://agentseal.org).

The Capacity Dock's provider-usage tracking was informed by [CodexBar](https://github.com/steipete/CodexBar) by Peter Steinberger ([@steipete](https://github.com/steipete)), an MIT-licensed menubar app for AI provider usage. Thanks.
