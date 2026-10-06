You are helping convert website content into an offline markdown knowledge base for an air-gapped VS Code Cline agent.

Objective:
Create a clean markdown vault from one or more webpages so an offline AI agent can find, understand, and apply the instructions later without internet access.

Before starting, ask clarifying questions if any of these are unknown:
1. What website/page(s) should be converted?
2. What is the target root folder name?
3. Is this for Cline rules, Cline skills, Claude Code skills, or general agent reference?
4. Should the output be optimized for human reading, AI retrieval, or both?
5. Are there sections that must be excluded, such as marketing content, pricing, examples, changelogs, ads, or navigation text?

Primary requirements:
- Ingest the webpage content.
- Remove irrelevant webpage noise such as menus, footers, ads, cookie notices, duplicate navigation, and promotional filler.
- Preserve technical instructions, configuration examples, commands, warnings, limitations, and best practices.
- Break content into small subject-specific markdown files.
- Create a folder structure that is easy for an AI agent to navigate by topic.
- Create one or more `index.md` files that map keywords, topics, and common user intents to the correct markdown files.
- Prefer concise files over large monolithic files.
- Do not invent facts that are not present in the source.
- If information is ambiguous or missing, mark it clearly as `Needs verification`.
- Preserve source URLs at the top of each generated file.
- Include a `last_reviewed` date in each file.
- Include related-file links where useful.

Recommended folder structure:

```text
knowledge-vault/
  index.md
  README.md
  sources.md
  topics/
    <topic-name>/
      index.md
      overview.md
      setup.md
      commands.md
      configuration.md
      examples.md
      troubleshooting.md
      limitations.md
      security.md
      references.md
  glossary/
    index.md
    terms.md
  workflows/
    index.md
    <workflow-name>.md
  snippets/
    index.md
    commands.md
    config-examples.md