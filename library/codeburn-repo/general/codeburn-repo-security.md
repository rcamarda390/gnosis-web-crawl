---
title: "Security Policy"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/SECURITY.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Security Policy."
relates_to:
---

# Security Policy

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/SECURITY.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Security Policy.

## Reporting a Vulnerability

Please report security vulnerabilities via [GitHub's private vulnerability reporting](https://github.com/getagentseal/codeburn/security/advisories/new) or by email to security@codeburn.app.

Do not open a public issue for security vulnerabilities.

## Scope

Security reports are welcome for:

- The CLI (src/)
- The menubar installer (src/menubar-installer.ts)
- The macOS menubar app (mac/)
- The desktop app (app/)
- The Windows app (windows/)
- The VS Code extension (vscode/)
- The GNOME extension (gnome/)
- The web dashboard (dash/)
- CI/CD workflows (.github/workflows/)

## Release Integrity

Menubar release assets include a .sha256 checksum file. The installer verifies the checksum before extracting and launching the downloaded bundle.
