---
title: "agentmemory README: agentmemory README (continued 2)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: agentmemory README (continued 2)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-3.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: agentmemory README (continued 2).

## agentmemory README (continued 2)

<p align="center">
  <a href="README.md">🇬🇧 English</a> •
  <a href="READMEs/README.zh-CN.md">🇨🇳 简体中文</a> •
  <a href="READMEs/README.zh-TW.md">🇹🇼 繁體中文</a> •
  <a href="READMEs/README.ja-JP.md">🇯🇵 日本語</a> •
  <a href="READMEs/README.ko-KR.md">🇰🇷 한국어</a> •
  <a href="READMEs/README.pt-PT.md">🇵🇹 Português</a> •
  <a href="READMEs/README.pt-BR.md">🇧🇷 Português (Brasil)</a> •
  <a href="READMEs/README.es-ES.md">🇪🇸 Español</a> •
  <a href="READMEs/README.de-DE.md">🇩🇪 Deutsch</a> •
  <a href="READMEs/README.fr-FR.md">🇫🇷 Français</a> •
  <a href="READMEs/README.it-IT.md">🇮🇹 Italiano</a> •
  <a href="READMEs/README.nl-NL.md">🇳🇱 Nederlands</a> •
  <a href="READMEs/README.pl-PL.md">🇵🇱 Polski</a> •
  <a href="READMEs/README.cs-CZ.md">🇨🇿 Čeština</a> •
  <a href="READMEs/README.ro-RO.md">🇷🇴 Română</a> •
  <a href="READMEs/README.hu-HU.md">🇭🇺 Magyar</a> •
  <a href="READMEs/README.el-GR.md">🇬🇷 Ελληνικά</a> •
  <a href="READMEs/README.sv-SE.md">🇸🇪 Svenska</a> •
  <a href="READMEs/README.da-DK.md">🇩🇰 Dansk</a> •
  <a href="READMEs/README.nb-NO.md">🇳🇴 Norsk</a> •
  <a href="READMEs/README.fi-FI.md">🇫🇮 Suomi</a> •
  <a href="READMEs/README.ru-RU.md">🇷🇺 Русский</a> •
  <a href="READMEs/README.uk-UA.md">🇺🇦 Українська</a> •
  <a href="READMEs/README.tr-TR.md">🇹🇷 Türkçe</a> •
  <a href="READMEs/README.he-IL.md">🇮🇱 עברית</a> •
  <a href="READMEs/README.ar-SA.md">🇸🇦 العربية</a> •
  <a href="READMEs/README.hi-IN.md">🇮🇳 हिन्दी</a> •
  <a href="READMEs/README.bn-BD.md">🇧🇩 বাংলা</a> •
  <a href="READMEs/README.ur-PK.md">🇵🇰 اردو</a> •
  <a href="READMEs/README.th-TH.md">🇹🇭 ไทย</a> •
  <a href="READMEs/README.vi-VN.md">🇻🇳 Tiếng Việt</a> •
  <a href="READMEs/README.id-ID.md">🇮🇩 Bahasa Indonesia</a> •
  <a href="READMEs/README.tl-PH.md">🇵🇭 Tagalog</a>
</p>

</details>

## agentmemory README (continued 3)

<p align="center">
  <a href="https://www.agent-memory.dev/demo.mp4">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="website/public/demo-poster.jpg" />
      <source media="(prefers-color-scheme: light)" srcset="assets/demo-light.gif" />
      <img src="assets/demo.gif" alt="Search memories, inspect crystals and explore the knowledge graph in the AgentMemory viewer" width="960" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://trendshift.io/repositories/25123" target="_blank"><img src="https://trendshift.io/api/badge/repositories/25123" alt="rohitg00/agentmemory | Trendshift" width="250" height="55"/></a>
</p>

<p align="center">
  The <a href="https://gist.github.com/rohitg00/2067ab416f7bbe447c1977edaaa681e2">original design notes</a> extend Karpathy's LLM Wiki pattern with confidence scoring, memory lifecycles, knowledge graphs and hybrid search.
</p>

<p align="center">
  <a href="#install">Install</a> &bull;
  <a href="#quick-start">Quick Start</a> &bull;
  <a href="#benchmarks">Benchmarks</a> &bull;
  <a href="#vs-competitors">vs Competitors</a> &bull;
  <a href="#works-with-every-agent">Agents</a> &bull;
  <a href="#native-skills-via-npx-skills-add">Skills</a> &bull;
  <a href="#workspaces">Teams and bots</a> &bull;
  <a href="#programmatic-access">Languages</a> &bull;
  <a href="#architecture">Architecture</a> &bull;
  <a href="#how-it-works">How It Works</a> &bull;
  <a href="#mcp-server">MCP</a> &bull;
  <a href="#real-time-viewer">Viewer</a> &bull;
  <a href="#configuration">Config</a> &bull;
  <a href="#api">API</a>
</p>

AgentMemory captures coding sessions, makes decisions and fixes searchable, and lets your agents recall them later. Keep one memory store across tools, inspect what was saved, and choose how much context reaches the model.
