---
title: "Alerting"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/alerting.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Alerting."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-alerting-2.md
---

# Alerting

> Source: https://docs.getbifrost.ai/deployment-guides/helm/alerting.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Alerting.

> Configure Bifrost Enterprise alert channels, rules, history retention, and webhook network controls in Helm

> [!NOTE]
>
> Alerting is an enterprise-only feature and requires the enterprise Bifrost image.

Helm renders bifrost.alerting into the generated config.json that Bifrost loads at startup. Use this page when you want alert channels and rules managed from values files.

For the runtime behavior and UI workflow, see [Alerting](by-subject/bifrost/enterprise/bifrost-enterprise-alerting-overview.md), [Alert Rules](by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-rules.md), [Alert Channels](by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-channels.md), and [Alert History](by-subject/bifrost/enterprise/bifrost-enterprise-alerting-alert-history.md).

> [!NOTE]
>
> Alert rules evaluate governance metrics. Define the referenced virtual keys, teams, customers, budgets, and rate limits under [bifrost.governance](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-governance.md), or create them through the Web UI or API before the rule is evaluated.

## Quick example

Create Kubernetes secrets for channel credentials and expose them as environment variables to the Bifrost pod:

```bash theme={null}
kubectl create secret generic bifrost-alerting-secrets \
  --from-literal=slack-webhook-url='https://hooks.slack.com/services/T000/B000/XXXX' \
  --from-literal=teams-webhook-url='https://example.webhook.office.com/workflows/XXXX' \
  --from-literal=pagerduty-routing-key='pd-routing-key' \
  --from-literal=webhook-url='https://hooks.example.com/alerts' \
  --from-literal=webhook-token='secret-token'
```

Reference those values from your Helm values file:

## Quick example (cont. 1)

```yaml theme={null}
env:
  - name: SLACK_WEBHOOK_URL
    valueFrom:
      secretKeyRef:
        name: bifrost-alerting-secrets
        key: slack-webhook-url
  - name: TEAMS_WEBHOOK_URL
    valueFrom:
      secretKeyRef:
        name: bifrost-alerting-secrets
        key: teams-webhook-url
  - name: PAGERDUTY_ROUTING_KEY
    valueFrom:
      secretKeyRef:
        name: bifrost-alerting-secrets
        key: pagerduty-routing-key
  - name: ALERT_WEBHOOK_URL
    valueFrom:
      secretKeyRef:
        name: bifrost-alerting-secrets
        key: webhook-url
  - name: ALERT_WEBHOOK_TOKEN
    valueFrom:
      secretKeyRef:
        name: bifrost-alerting-secrets
        key: webhook-token

bifrost:
  alerting:
    history_retention_days: 365
    evaluation_interval_seconds: 10
    webhook_network:
      allow_http: false
      allow_private_network: false

    channels:
      - id: "slack-platform"
        name: "Platform Slack"
        type: "slack"
        enabled: true
        config:
          webhook_url: "env.SLACK_WEBHOOK_URL"
        cooldown_seconds: 60

      - id: "pagerduty-prod"
        name: "Production PagerDuty"
        type: "pagerduty"
        enabled: true
        config:
          routing_key: "env.PAGERDUTY_ROUTING_KEY"

      - id: "ops-webhook"
        name: "Ops webhook"
        type: "webhook"
        enabled: true
        config:
          url: "env.ALERT_WEBHOOK_URL"
          headers:
            X-Alert-Token: "env.ALERT_WEBHOOK_TOKEN"

    rules:
      - id: "vk-budget-80"
        name: "Virtual key budget at 80%"
        enabled: true
        scope_type: "virtual_key"
        scope_id: "vk-platform"
        cel_expression: "budget_usage_percent >= 80.0"
        channel_ids: ["slack-platform"]
        cooldown_seconds: 300

      - id: "team-requests-90"
        name: "Team request limit at 90%"
        enabled: true
        scope_type: "team"
        scope_id: "team-platform"
        cel_expression: "rate_limit_request_usage_percent >= 90.0"
        channel_ids: ["slack-platform", "ops-webhook"]
        notify_once_per_reset_cycle: true
```

## Quick example (cont. 2)

Apply the values:

```bash theme={null}
helm upgrade bifrost bifrost/bifrost --reuse-values -f alerting-values.yaml
```
