---
title: "Terraform + k8s: Terraform + k8s (continued 15)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/k8s.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Terraform + k8s: Terraform + k8s (continued 15)."
relates_to: ["bifrost-deployment-guides-k8s", "bifrost-deployment-guides-k8s-9", "bifrost-deployment-guides-k8s-11"]
---

# Terraform + k8s

> Source: https://docs.getbifrost.ai/deployment-guides/k8s.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Terraform + k8s: Terraform + k8s (continued 15).

## Terraform + k8s (continued 15)

  </Tab>

  <Tab title="GCP">
    ## 1. Volume Configuration

    Create a GCP persistent disk, persistent volume, and persistent volume claim for Bifrost data storage.

    <Note>
      This example uses the Compute Engine persistent disk CSI driver (`pd.csi.storage.gke.io`), which must be enabled on the GKE cluster.
    </Note>

## Terraform + k8s (continued 16)

    ```terraform theme={null}
    locals {
      service_name = "bifrost-service"
    }

    resource "kubernetes_namespace" "bifrost_namespace" {
      metadata {
        name = var.namespace
      }
    }

    resource "google_compute_disk" "bifrost_disk" {
      name = "bifrost-disk"
      size = var.volume_size_gb
      type = "pd-ssd"
      zone = "${var.region}-${var.main_zone}"

      lifecycle {
        ignore_changes = [labels]
      }
    }

    resource "kubernetes_persistent_volume" "bifrost_volume" {
      metadata {
        name = "bifrost-volume"
      }
      spec {
        capacity = {
          storage = "${var.volume_size_gb}Gi"
        }
        access_modes                     = ["ReadWriteOnce"]
        persistent_volume_reclaim_policy = "Retain"
        storage_class_name               = "premium-rwo"
        persistent_volume_source {
          csi {
            driver        = "pd.csi.storage.gke.io"
            volume_handle = google_compute_disk.bifrost_disk.id
            fs_type       = "ext4"
          }
        }
        node_affinity {
          required {
            node_selector_term {
              match_expressions {
                key      = "topology.kubernetes.io/zone"
                operator = "In"
                values   = [google_compute_disk.bifrost_disk.zone]
              }
            }
          }
        }
      }
      depends_on = [google_compute_disk.bifrost_disk]

      lifecycle {
        prevent_destroy = false
      }
    }

    resource "kubernetes_persistent_volume_claim" "bifrost_volume_claim" {
      metadata {
        name      = "bifrost-volume-claim"
        namespace = kubernetes_namespace.bifrost_namespace.metadata[0].name
      }
      spec {
        access_modes = ["ReadWriteOnce"]
        resources {
          requests = {
            storage = "${var.volume_size_gb}Gi"
          }
        }
        storage_class_name = "premium-rwo"
        volume_name        = "bifrost-volume"
      }
      depends_on = [kubernetes_persistent_volume.bifrost_volume]
    }
    ```
