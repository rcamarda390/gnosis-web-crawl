---
title: "Webhooks: Configure webhooks to support mutual TLS"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhooks
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhooks: Configure webhooks to support mutual TLS."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks-4.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks-6.md
---

# Webhooks

> Source: https://docs.gitlab.com/user/project/integrations/webhooks · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Webhooks: Configure webhooks to support mutual TLS.

## Configure webhooks to support mutual TLS

- Offering: GitLab Self-Managed

Configure webhooks to support mutual TLS by setting a global client certificate in PEM format.

Prerequisites:

- You must be a GitLab administrator.

To configure mutual TLS for webhooks:

1. Prepare a client certificate in PEM format.
1. Optional. Protect the certificate with a PEM passphrase.
1. Configure GitLab to use the certificate.

Linux package (Omnibus):

1. Edit /etc/gitlab/gitlab.rb:

   ```ruby
   gitlab_rails['http_client']['tls_client_cert_file'] = '<PATH TO CLIENT PEM FILE>'
   gitlab_rails['http_client']['tls_client_cert_password'] = '<OPTIONAL PASSWORD>'
   ```

1. Save the file and reconfigure GitLab:

   ```shell
   sudo gitlab-ctl reconfigure
   ```

Docker:

1. Edit docker-compose.yml:

   ```yaml
   version: "3.6"
   services:
     gitlab:
       image: 'gitlab/gitlab-ee:latest'
       restart: always
       hostname: 'gitlab.example.com'
       environment:
         GITLAB_OMNIBUS_CONFIG: |
            gitlab_rails['http_client']['tls_client_cert_file'] = '<PATH TO CLIENT PEM FILE>'
            gitlab_rails['http_client']['tls_client_cert_password'] = '<OPTIONAL PASSWORD>'
   ```

1. Save the file and restart GitLab:

   ```shell
   docker compose up -d
   ```

Self-compiled (source):

1. Edit /home/git/gitlab/config/gitlab.yml:

   ```yaml
   production: &base
     http_client:
       tls_client_cert_file: '<PATH TO CLIENT PEM FILE>'
       tls_client_cert_password: '<OPTIONAL PASSWORD>'
   ```

1. Save the file and restart GitLab:

   ```shell
   # For systems running systemd
   sudo systemctl restart gitlab.target

   # For systems running SysV init
   sudo service gitlab restart
   ```

After configuration, GitLab presents this certificate to the server during TLS handshakes for webhook connections.

## Configure firewalls for webhook traffic

Configure firewalls for webhook traffic based on how GitLab sends webhooks:

- Asynchronously from Sidekiq nodes (most common)
- Synchronously from Rails nodes (in specific cases)

Webhooks are sent synchronously from Rails nodes when you test or retry a webhook in the UI.

When configuring firewalls, ensure both Sidekiq and Rails nodes can send webhook traffic.

## Manage webhooks

Monitor and maintain your configured webhooks in GitLab.

## View webhook request history

View the history of webhook requests to monitor their performance and troubleshoot issues.

Prerequisites:

- For project webhooks, you must have the Maintainer or Owner role for the project.
- For group webhooks, you must have the Owner role for the group.

To view the request history for a webhook:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Settings > Webhooks.
1. Select Edit for the webhook.
1. Go to the Recent events section.

The Recent events section displays all requests made to a webhook in the last two days.
The table includes:

- HTTP status code:
  - Green for 200-299 codes
  - Red for other codes
  - internal error for failed deliveries
- Triggered event
- Elapsed time of the request
- Relative time the request was made

Webhook event log showing status codes and response times

#### Inspect request and response details

Prerequisites:

- For project webhooks, you must have the Maintainer or Owner role for the project.
- For group webhooks, you must have the Owner role for the group.

Each webhook request in Recent events has a Request details page.
This page contains the body and headers of:

- The response GitLab received from the webhook receiver endpoint
- The webhook request GitLab sent

To inspect the request and response details of a webhook event:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Settings > Webhooks.
1. Select Edit for the webhook.
1. Go to the Recent events section.
1. Select View details for the event.

To send the request again with the same data and the same Idempotency-Key header, select Resend Request.
If the webhook URL has changed, you cannot resend the request.
You can also resend the request programmatically through the project webhooks API.
