---
title: "Skills: Bundling Supporting Files"
category: customization
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/customization/skills.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use Skills: Bundling Supporting Files."
relates_to:
  - by-subject/cline/customization/cline-customization-skills.md
  - by-subject/cline/customization/cline-customization-skills-2.md
---

# Skills

> Source: https://docs.cline.bot/customization/skills.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Skills: Bundling Supporting Files.

## Bundling Supporting Files

Skills can include additional files that Cline accesses only when needed.

```text title="Directory structure" theme={"system"}
complex-skill/
├── SKILL.md
├── docs/
│   ├── setup.md
│   └── troubleshooting.md
├── templates/
│   └── config.yaml
└── scripts/
    └── validate.py
```

## docs/

Use docs for information that's too detailed for SKILL.md or only relevant in specific situations:

* Advanced configuration options
* Troubleshooting guides for edge cases
* Reference material (API schemas, database schemas)
* Platform-specific instructions

A deployment skill might have docs/aws.md, docs/gcp.md, and docs/azure.md. Cline loads only the relevant platform guide based on your request.

## templates/

Use templates when your skill creates configuration files, boilerplate code, or structured documents:

* Config files (Terraform, Docker Compose, CI/CD pipelines)
* Code scaffolding (component templates, test fixtures)
* Documentation templates (README, API docs)

A project setup skill could include templates/dockerfile, templates/docker-compose.yml, and templates/.env.example that Cline customizes for each new project.

## scripts/

Use scripts for deterministic operations where you want consistent behavior:

* Validation (linting configs, checking prerequisites)
* Data processing (parsing, formatting, transforming)
* Complex calculations (cost estimation, resource sizing)
* API interactions (fetching data, running health checks)

Scripts are token-efficient because only their output enters context, not the code itself. A 500-line validation script produces a simple "Passed" or detailed error messages without consuming any context for the script logic.

## Referencing Bundled Files

Reference these files in your SKILL.md instructions:

```markdown title="SKILL.md (referencing bundled files)" theme={"system"}
For initial setup, follow [setup.md](docs/setup.md).
Use the config template at `templates/config.yaml` as a starting point.
Run the validation script to check your configuration:

python scripts/validate.py
```

Cline reads documentation files using read_file when the instructions reference them. Scripts can be executed directly, and only the script's output enters the context window.

| Use Scripts For | Use Instructions For |
| - | - |
| Deterministic operations (validation, formatting) | Flexible guidance that adapts to context |
| Complex computations | Decision-making processes |
| Operations that need reliability | Steps that might vary by situation |
| Anything you'd rather not consume tokens explaining | Best practices and patterns |

## Example: Data Analysis Skill

Here's a practical skill for data analysis tasks. Create a directory called data-analysis/ with this SKILL.md:

```markdown title="data-analysis/SKILL.md" theme={"system"}
---
name: data-analysis
description: Analyze data files and generate insights. Use when working with CSV, Excel, or JSON data files that need exploration, cleaning, or visualization.
---

# Data Analysis

When analyzing data files, follow this process:

## 1. Understand the Data
- Read a sample of the file to understand its structure
- Identify column types and data quality issues
- Note any missing values or anomalies

## 2. Ask Clarifying Questions
Before diving in, ask the user:
- What specific insights are they looking for?
- Are there any known data quality issues?
- What format do they want for the output?

## 3. Perform Analysis
Use pandas for data manipulation:

import pandas as pd

# Load and explore
df = pd.read_csv("data.csv")
print(df.head())
print(df.describe())
print(df.info())

For visualization, prefer matplotlib or seaborn depending on complexity.
```

Skills transform Cline from a general-purpose assistant into a specialist that knows your domain. Start with one skill for a task you repeat often, test it, and iterate on the description until it triggers reliably.
