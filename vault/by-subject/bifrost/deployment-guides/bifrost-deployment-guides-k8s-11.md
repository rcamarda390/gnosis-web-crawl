---
title: "Terraform + k8s: Terraform + k8s (continued 17)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/k8s.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Terraform + k8s: Terraform + k8s (continued 17)."
relates_to: ["bifrost-deployment-guides-k8s", "bifrost-deployment-guides-k8s-10", "bifrost-deployment-guides-k8s-12"]
---

# Terraform + k8s

> Source: https://docs.getbifrost.ai/deployment-guides/k8s.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Terraform + k8s: Terraform + k8s (continued 17).

## Terraform + k8s (continued 17)

    ## 2. Configuration Secret

    Create a Kubernetes secret to store Bifrost configuration with Postgres backend.

    <Note>
      This configuration uses Postgres for both config store and logs store. The secret is mounted as a file at `/app/data/config.json` in the container.
    </Note>

    ```terraform theme={null}
    resource "kubernetes_secret" "bifrost_config" {
      metadata {
        name      = "bifrost-config"
        namespace = kubernetes_namespace.bifrost_namespace.metadata[0].name
      }

      data = {
        "config.json" = jsonencode({
          "config_store" : {
            "enabled" : true,
            "type" : "postgres",
            "config" : {
              "host" : "${var.pg_host}",
              "port" : "${var.pg_port}",
              "user" : "${var.pg_user}",
              "password" : "${var.pg_password}",
              "db_name" : "${var.pg_database}",
              "ssl_mode": "disable"
            }
          },
          "logs_store" : {
            "enabled" : true,
            "type" : "postgres",
            "config" : {
              "host" : "${var.pg_host}",
              "port" : "${var.pg_port}",
              "user" : "${var.pg_user}",
              "password" : "${var.pg_password}",
              "db_name" : "${var.pg_database}",
              "ssl_mode": "disable"
            }
          }
        })
      }

      type = "Opaque"
      depends_on = [kubernetes_namespace.bifrost_namespace]
    }
    ```

    ## 3. Deployment Configuration

    Create the Bifrost deployment with proper security contexts and volume mounts.

    <Note>
      **Volume Permissions**: The deployment includes an init container that sets proper ownership (1000:1000) and permissions (755) on the mounted volume. This ensures the Bifrost container can read/write to the volume.

## Terraform + k8s (continued 18)

      * `fs_group: 1000` sets the volume's group ownership
      * `run_as_user: 1000` runs the container as non-root user
      * Init container runs as root to fix permissions before the main container starts
    </Note>
