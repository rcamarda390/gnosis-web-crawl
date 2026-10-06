---
title: "Terraform + k8s: Terraform + k8s (continued 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/k8s.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Terraform + k8s: Terraform + k8s (continued 2)."
relates_to: ["bifrost-deployment-guides-k8s", "bifrost-deployment-guides-k8s-3"]
---

# Terraform + k8s

> Source: https://docs.getbifrost.ai/deployment-guides/k8s.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Terraform + k8s: Terraform + k8s (continued 2).

## Terraform + k8s (continued 2)

    ```terraform theme={null}
    locals {
      service_name = "bifrost-service"
    }

    resource "kubernetes_namespace" "bifrost_namespace" {
      metadata {
        name = var.namespace
      }
    }

    resource "aws_ebs_volume" "bifrost_disk" {
      availability_zone = "${var.region}${var.main_zone}"
      size              = var.volume_size_gb
      type              = "gp3"
      encrypted         = true

      tags = {
        Name = "bifrost-disk"
      }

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
        storage_class_name               = "gp3"
        persistent_volume_source {
          csi {
            driver        = "ebs.csi.aws.com"
            volume_handle = aws_ebs_volume.bifrost_disk.id
            fs_type       = "ext4"
          }
        }
        node_affinity {
          required {
            node_selector_term {
              match_expressions {
                key      = "topology.kubernetes.io/zone"
                operator = "In"
                values   = [aws_ebs_volume.bifrost_disk.availability_zone]
              }
            }
          }
        }
      }
      depends_on = [aws_ebs_volume.bifrost_disk]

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
        storage_class_name = "gp3"
        volume_name        = "bifrost-volume"
      }
      depends_on = [kubernetes_persistent_volume.bifrost_volume]
    }
    ```

## Terraform + k8s (continued 3)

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
