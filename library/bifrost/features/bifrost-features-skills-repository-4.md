---
title: "Skills Repository: Configure marketplace access"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/skills-repository.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Skills Repository: Configure marketplace access."
relates_to:
  - by-subject/bifrost/features/bifrost-features-skills-repository.md
  - by-subject/bifrost/features/bifrost-features-skills-repository-3.md
  - by-subject/bifrost/features/bifrost-features-skills-repository-5.md
---

# Skills Repository

> Source: https://docs.getbifrost.ai/features/skills-repository.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Skills Repository: Configure marketplace access.

## Configure marketplace access

Marketplace registration and serving require both:

* An External Client URL in Skills → Skills Settings. Set Bifrost's public base URL, such as https://bifrost.example.com, and select Save Changes. Use an address reachable by the clients installing skills.
* The git binary on the Bifrost server's PATH. Restart Bifrost after installing Git so it detects the binary.

You can also set the URL in config.json:

```json theme={null}
{
  "client": {
    "skills_external_client_url": "https://bifrost.example.com"
  }
}
```

For Helm deployments, set the corresponding chart value:

```yaml theme={null}
bifrost:
  client:
    skillsExternalClientUrl: https://bifrost.example.com
```

The field supports environment references such as env.BIFROST_SKILLS_URL and vault references. Through the [configuration API](https://docs.getbifrost.ai/api-reference/configuration/update-configuration.md), update client_config.skills_external_client_url while preserving your other configuration fields.

If the URL is unset or resolves to an empty value, the dashboard disables Register as Marketplace, and marketplace catalog and Git endpoints return 503 Service Unavailable when Git is installed. Bifrost does not derive marketplace URLs from Host or forwarded request headers. If Git is missing, marketplace routes are not registered.

Skill creation, import, editing, versioning, and direct downloads remain available without a marketplace URL or Git. Only marketplace registration and serving are disabled.

Once the prerequisites above are configured and your repository has skills, click Register as Marketplace in the Skills Repository header. The menu provides a Git repository URL for Claude Desktop and Cowork, plus CLI commands for Claude Code and Codex.

Bifrost Register as Marketplace menu showing the Claude Desktop and Cowork Git URL

## Claude Desktop and Cowork

1. In Bifrost, open Skills Repository and click Register as Marketplace.

2. Select Claude Desktop / Cowork to copy the marketplace Git URL:

   ```text theme={null}
   <your-bifrost-url>/api/skills/serve/claude-code.git
   ```

3. In Claude Desktop, open Customize, then select the Plugins tab.

4. Click Add and select Add marketplace.

Claude Desktop Plugins page with the Add marketplace option open

5. Paste the Bifrost marketplace URL into the URL field, then click Sync.

Claude Desktop Add marketplace dialog containing the Bifrost Git repository URL

6. Open the bifrost-skills marketplace and install the skill you want. Bifrost publishes each skill as bifrost-{skill-name} and also provides bifrost-all-skills.

Claude Desktop showing Bifrost plugins available to install

7. Enable the installed plugin.

Claude Desktop showing an installed and enabled Bifrost plugin

8. Start a new chat or Cowork task, type /, then select the skill command.

Claude Desktop slash command menu showing an installed Bifrost skill

> [!NOTE]
>
> This flow adds a personal marketplace. Organization-managed plugin marketplaces use Anthropic's GitHub integration and do not accept an arbitrary Bifrost Git URL.

## Claude Code

```bash theme={null}
claude plugin marketplace add <your-bifrost-url>/api/skills/serve/claude-code/.claude-plugin/marketplace.json
```

## Codex

```bash theme={null}
codex plugin marketplace add <your-bifrost-url>/api/skills/serve/codex
```

> [!NOTE]
>
> If Register as Marketplace is disabled, check the URL in Skills → Skills Settings and Git availability on the server. See Configure marketplace access.
