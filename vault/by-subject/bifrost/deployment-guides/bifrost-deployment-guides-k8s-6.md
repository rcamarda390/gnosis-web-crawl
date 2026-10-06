---
title: "Terraform + k8s: Terraform + k8s (continued 8)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/k8s.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Terraform + k8s: Terraform + k8s (continued 8)."
relates_to: ["bifrost-deployment-guides-k8s", "bifrost-deployment-guides-k8s-5", "bifrost-deployment-guides-k8s-7"]
---

# Terraform + k8s

> Source: https://docs.getbifrost.ai/deployment-guides/k8s.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Terraform + k8s: Terraform + k8s (continued 8).

## Terraform + k8s (continued 8)

  </Tab>

  <Tab title="Azure">
    ## 1. Volume Configuration

    Create an Azure managed disk, persistent volume, and persistent volume claim for Bifrost data storage.

    <Note>
      This example uses the Azure Disks CSI driver (`disk.csi.azure.com`), which must be enabled on the AKS cluster.
    </Note>

## Terraform + k8s (continued 9)

    ```terraform theme={null}
    locals {
      service_name = "bifrost-service"
    }

    resource "kubernetes_namespace" "bifrost_namespace" {
      metadata {
        name = var.namespace
      }
    }

    resource "azurerm_managed_disk" "bifrost_disk" {
      name                 = "bifrost-disk"
      location             = var.region
      resource_group_name  = var.resource_group_name
      storage_account_type = "Premium_LRS"
      create_option        = "Empty"
      disk_size_gb         = var.volume_size_gb

      lifecycle {
        ignore_changes = [tags]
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
        storage_class_name               = "managed-csi-premium"
        persistent_volume_source {
          csi {
            driver        = "disk.csi.azure.com"
            volume_handle = azurerm_managed_disk.bifrost_disk.id
            fs_type       = "ext4"
          }
        }
      }
      depends_on = [azurerm_managed_disk.bifrost_disk]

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
        storage_class_name = "managed-csi-premium"
        volume_name        = "bifrost-volume"
      }
      depends_on = [kubernetes_persistent_volume.bifrost_volume]
    }
    ```

    ## 2. Configuration Secret

## Terraform + k8s (continued 10)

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
