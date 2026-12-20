resource "google_cloud_run_v2_service" "cloud_cost_api" {
  name     = "cloud-cost-api"
  location = var.region

  template {
    service_account = google_service_account.cloud_run_sa.email
    containers {
      image = "us-docker.pkg.dev/cloud-cost-monitoring-517006/cloud-cost-api/cloud-cost-api:v1"

      ports {
        container_port = 8080
      }
    }
  }
}