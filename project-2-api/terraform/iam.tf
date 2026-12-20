resource "google_service_account" "cloud_run_sa" {
  account_id   = "cloud-cost-runner"
  display_name = "Cloud Cost API Service Account"
  description  = "Runtime identity for Cloud Cost Monitoring API"
}