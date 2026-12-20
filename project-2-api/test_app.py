
from app import app


def test_health_endpoint():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.is_json

    data = response.get_json()
    assert data["status"] == "healthy"


def test_cost_summary():
    client = app.test_client()

    response = client.get("/cost/summary")

    assert response.status_code == 200
    assert response.is_json

    data = response.get_json()

    assert "total_expenditure" in data
    assert "currency" in data
    assert "number_of_records" in data
    assert data["currency"] == "USD"
    assert data["number_of_records"] == 120


def test_cost_by_service():
    client = app.test_client()

    response = client.get("/cost/services")

    assert response.status_code == 200
    assert response.is_json

    data = response.get_json()

    assert "service_wise_cost" in data
    assert len(data["service_wise_cost"]) > 0


def test_cost_by_project():
    client = app.test_client()

    response = client.get("/cost/projects")

    assert response.status_code == 200
    assert response.is_json

    data = response.get_json()

    assert "project_wise_cost" in data
    assert len(data["project_wise_cost"]) > 0


def test_top_services():
    client = app.test_client()

    response = client.get("/cost/top-services")

    assert response.status_code == 200
    assert response.is_json

    data = response.get_json()

    assert "top_three_services" in data
    assert len(data["top_three_services"]) == 3


def test_daily_cost():
    client = app.test_client()

    response = client.get("/cost/daily_cost")

    assert response.status_code == 200
    assert response.is_json

    data = response.get_json()

    assert "daily_wise_cost" in data
    assert "average_daily_cost" in data
    assert "highest_spending_day" in data
    assert "lowest_spending_day" in data


def test_anomaly_detection():
    client = app.test_client()

    response = client.get("/cost/anomalies")

    assert response.status_code == 200
    assert response.is_json

    data = response.get_json()

    assert "average_cost_by_service" in data
    assert "threshold_by_service" in data
    assert "anomalies" in data

    assert len(data["anomalies"]) > 0

    for anomaly in data["anomalies"]:
        assert anomaly["actual_cost"] > anomaly["threshold"]
