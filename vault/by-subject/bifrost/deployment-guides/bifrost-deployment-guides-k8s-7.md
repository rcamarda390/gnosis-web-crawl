---
title: "Terraform + k8s: Terraform + k8s (continued 11)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/k8s.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Terraform + k8s: Terraform + k8s (continued 11)."
relates_to: ["bifrost-deployment-guides-k8s", "bifrost-deployment-guides-k8s-6", "bifrost-deployment-guides-k8s-8"]
---

# Terraform + k8s

> Source: https://docs.getbifrost.ai/deployment-guides/k8s.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Terraform + k8s: Terraform + k8s (continued 11).

## Terraform + k8s (continued 11)

      * `fs_group: 1000` sets the volume's group ownership
      * `run_as_user: 1000` runs the container as non-root user
      * Init container runs as root to fix permissions before the main container starts
    </Note>

## Terraform + k8s (continued 12)

    ```terraform theme={null}
    resource "kubernetes_deployment" "bifrost_deployment" {
      metadata {
        name      = local.service_name
        namespace = kubernetes_namespace.bifrost_namespace.metadata[0].name
        labels = {
          app = local.service_name
          env = var.env
        }
      }

      spec {
        replicas = var.replica_count

        selector {
          match_labels = {
            app = local.service_name
          }
        }

        template {
          metadata {
            labels = {
              app = local.service_name
              env = var.env
            }
          }

          spec {
            security_context {
              fs_group               = 1000
              fs_group_change_policy = "OnRootMismatch"
            }

            init_container {
              name    = "fix-permissions"
              image   = "busybox:latest"
              command = ["sh", "-c", "chown -R 1000:1000 /app/data && chmod -R 755 /app/data"]

              security_context {
                run_as_user = 0
              }

              volume_mount {
                name       = "bifrost-volume"
                mount_path = "/app/data"
              }
            }

            container {
              name  = "bifrost-service"
              image = "maximhq/bifrost:${var.image_tag}"

              port {
                container_port = 8080
                name           = "http"
              }

              security_context {
                run_as_user                = 1000
                run_as_group               = 1000
                run_as_non_root            = true
                allow_privilege_escalation = false
              }

              resources {
                requests = {
                  cpu    = "250m"
                  memory = "512Mi"
                }
                limits = {
                  cpu    = "500m"
                  memory = "1Gi"
                }
              }

              volume_mount {
                name       = "bifrost-volume"
                mount_path = "/app/data"
              }

              volume_mount {
                name       = "config-volume"
                mount_path = "/app/data/config.json"
                sub_path   = "config.json"
              }

              liveness_probe {
                http_get {
                  path = "/health"
                  port = 8080
                }
                initial_delay_seconds = 30
                period_seconds        = 10
                timeout_seconds       = 5
                failure_threshold     = 3
              }

              readiness_probe {
                http_get {
                  path = "/health"
                  port = 8080
                }
                initial_delay_seconds = 10
                period_seconds        = 5
                timeout_seconds       = 3
                failure_threshold     = 3
              }
            }

            volume {
              name = "bifrost-volume"
              persistent_volume_claim {
                claim_name = "bifrost-volume-claim"
              }
            }

            volume {
              name = "config-volume"
              secret {
                secret_name = kubernetes_secret.bifrost_config.metadata[0].name
              }
            }
          }
        }
      }
      depends_on = [kubernetes_secret.bifrost_config, kubernetes_persistent_volume_claim.bifrost_volume_claim]
    }
    ```
