---
title: "Terraform + k8s: Terraform + k8s (continued 22)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/k8s.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Terraform + k8s: Terraform + k8s (continued 22)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-k8s.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-k8s-11.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-k8s-13.md
---

# Terraform + k8s

> Source: https://docs.getbifrost.ai/deployment-guides/k8s.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terraform + k8s: Terraform + k8s (continued 22).

## Terraform + k8s (continued 22)

>   spec {
>     access_modes = ["ReadWriteOnce"]
>     resources {
>       requests = {
>         storage = "${var.volume_size_gb}Gi"
>       }
>     }
>     storage_class_name = "premium-rwo"
>     volume_name        = "bifrost-volume"
>   }
>   depends_on = [kubernetes_persistent_volume.bifrost_volume]
> }
>
> # Configuration Secret
> resource "kubernetes_secret" "bifrost_config" {
>   metadata {
>     name      = "bifrost-config"
>     namespace = kubernetes_namespace.bifrost_namespace.metadata[0].name
>   }
>
>   data = {
>     "config.json" = jsonencode({
>       "config_store" : {
>         "enabled" : true,
>         "type" : "postgres",
>         "config" : {
>           "host" : "${var.pg_host}",
>           "port" : "${var.pg_port}",
>           "user" : "${var.pg_user}",
>           "password" : "${var.pg_password}",
>           "db_name" : "${var.pg_database}",
>           "ssl_mode": "disable"
>         }
>       },
>       "logs_store" : {
>         "enabled" : true,
>         "type" : "postgres",
>         "config" : {
>           "host" : "${var.pg_host}",
>           "port" : "${var.pg_port}",
>           "user" : "${var.pg_user}",
>           "password" : "${var.pg_password}",
>           "db_name" : "${var.pg_database}",
>           "ssl_mode": "disable"
>         }
>       }
>     })
>   }
>
>   type = "Opaque"
>   depends_on = [kubernetes_namespace.bifrost_namespace]
> }
>
> # Deployment Configuration
> resource "kubernetes_deployment" "bifrost_deployment" {
>   metadata {
>     name      = local.service_name
>     namespace = kubernetes_namespace.bifrost_namespace.metadata[0].name
>     labels = {
>       app = local.service_name
>       env = var.env
>     }
>   }
>
>   spec {
>     replicas = var.replica_count
>
>     selector {
>       match_labels = {
>         app = local.service_name
>       }
>     }
>
>     template {
>       metadata {
>         labels = {
>           app = local.service_name
>           env = var.env
>         }

## Terraform + k8s (continued 23)

>       }
>
>       spec {
>         security_context {
>           fs_group               = 1000
>           fs_group_change_policy = "OnRootMismatch"
>         }
>
>         init_container {
>           name    = "fix-permissions"
>           image   = "busybox:latest"
>           command = ["sh", "-c", "chown -R 1000:1000 /app/data && chmod -R 755 /app/data"]
>
>           security_context {
>             run_as_user = 0
>           }
>
>           volume_mount {
>             name       = "bifrost-volume"
>             mount_path = "/app/data"
>           }
>         }
>
>         container {
>           name  = "bifrost-service"
>           image = "maximhq/bifrost:${var.image_tag}"
>
>           port {
>             container_port = 8080
>             name           = "http"
>           }
>
>           security_context {
>             run_as_user                = 1000
>             run_as_group               = 1000
>             run_as_non_root            = true
>             allow_privilege_escalation = false
>           }
>
>           resources {
>             requests = {
>               cpu    = "250m"
>               memory = "512Mi"
>             }
>             limits = {
>               cpu    = "500m"
>               memory = "1Gi"
>             }
>           }
>
>           volume_mount {
>             name       = "bifrost-volume"
>             mount_path = "/app/data"
>           }
>
>           volume_mount {
>             name       = "config-volume"
>             mount_path = "/app/data/config.json"
>             sub_path   = "config.json"
>           }
>
>           liveness_probe {
>             http_get {
>               path = "/health"
>               port = 8080
>             }
>             initial_delay_seconds = 30
>             period_seconds        = 10
>             timeout_seconds       = 5
>             failure_threshold     = 3
>           }
>
>           readiness_probe {
>             http_get {
>               path = "/health"
