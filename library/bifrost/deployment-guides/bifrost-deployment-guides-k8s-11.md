---
title: "Terraform + k8s: Terraform + k8s (continued 20)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/k8s.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Terraform + k8s: Terraform + k8s (continued 20)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-k8s.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-k8s-10.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-k8s-12.md
---

# Terraform + k8s

> Source: https://docs.getbifrost.ai/deployment-guides/k8s.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terraform + k8s: Terraform + k8s (continued 20).

## Terraform + k8s (continued 20)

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
>               port = 8080
>             }
>             initial_delay_seconds = 10
>             period_seconds        = 5
>             timeout_seconds       = 3
>             failure_threshold     = 3
>           }
>         }
>
>         volume {
>           name = "bifrost-volume"
>           persistent_volume_claim {
>             claim_name = "bifrost-volume-claim"
>           }
>         }
>
>         volume {
>           name = "config-volume"
>           secret {
>             secret_name = kubernetes_secret.bifrost_config.metadata[0].name
>           }
>         }
>       }
>     }
>   }
>   depends_on = [kubernetes_secret.bifrost_config, kubernetes_persistent_volume_claim.bifrost_volume_claim]
> }
> ```
>
> ## 4. Service Configuration
>
> Create a Kubernetes service to expose the Bifrost deployment.
>
> ```terraform theme={null}
> resource "kubernetes_service" "bifrost_service" {
>   metadata {
>     name      = local.service_name
>     namespace = kubernetes_namespace.bifrost_namespace.metadata[0].name
>     labels = {
>       app = local.service_name
>     }
>   }
>
>   spec {
>     selector = {
>       app = local.service_name
>     }
>
>     port {

## Terraform + k8s (continued 21)

>       name        = "http"
>       port        = 80
>       target_port = 8080
>       protocol    = "TCP"
>     }
>
>     type = "ClusterIP"
>   }
> }
> ```
>
> ## Combined Resource Configuration
>
> Here's the Terraform resource configuration combining all components. Provider configuration and variable declarations remain in your Terraform project.
>
> ```terraform theme={null}
> locals {
>   service_name = "bifrost-service"
> }
>
> resource "kubernetes_namespace" "bifrost_namespace" {
>   metadata {
>     name = var.namespace
>   }
> }
>
> # Volume Configuration
> resource "google_compute_disk" "bifrost_disk" {
>   name = "bifrost-disk"
>   size = var.volume_size_gb
>   type = "pd-ssd"
>   zone = "${var.region}-${var.main_zone}"
>
>   lifecycle {
>     ignore_changes = [labels]
>   }
> }
>
> resource "kubernetes_persistent_volume" "bifrost_volume" {
>   metadata {
>     name = "bifrost-volume"
>   }
>   spec {
>     capacity = {
>       storage = "${var.volume_size_gb}Gi"
>     }
>     access_modes                     = ["ReadWriteOnce"]
>     persistent_volume_reclaim_policy = "Retain"
>     storage_class_name               = "premium-rwo"
>     persistent_volume_source {
>       csi {
>         driver        = "pd.csi.storage.gke.io"
>         volume_handle = google_compute_disk.bifrost_disk.id
>         fs_type       = "ext4"
>       }
>     }
>     node_affinity {
>       required {
>         node_selector_term {
>           match_expressions {
>             key      = "topology.kubernetes.io/zone"
>             operator = "In"
>             values   = [google_compute_disk.bifrost_disk.zone]
>           }
>         }
>       }
>     }
>   }
>   depends_on = [google_compute_disk.bifrost_disk]
>
>   lifecycle {
>     prevent_destroy = false
>   }
> }
>
> resource "kubernetes_persistent_volume_claim" "bifrost_volume_claim" {
>   metadata {
>     name      = "bifrost-volume-claim"
>     namespace = kubernetes_namespace.bifrost_namespace.metadata[0].name
>   }
