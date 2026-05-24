import pytest
from unittest.mock import patch
from fastapi.testclient import TestClient
from pydantic import ValidationError
from main import app, clean_data, enrich_data, validate_data, detect_anomalies

client = TestClient(app)


@pytest.fixture
def data_fixture():
    return {"name": "Test Data", "value": 123, "timestamp": "2023-10-01T12:00:00"}


@pytest.fixture
def mock_llm_response():
    return {
        "cleaned_data": {
            "name": "Test Data Cleaned",
            "value": 123,
            "timestamp": "2023-10-01T12:00:00",
        }
    }


def test_clean_data_success(data_fixture, mock_llm_response):
    with patch(
        "main.llm_cleaning_function", return_value=mock_llm_response
    ) as mock_llm:
        cleaned_data = clean_data(data_fixture)
        assert cleaned_data == mock_llm_response["cleaned_data"]
        mock_llm.assert_called_once_with(data_fixture)


def test_clean_data_invalid_input():
    invalid_data = {"name": 123, "value": "not a number"}
    with pytest.raises(ValidationError):
        clean_data(invalid_data)


def test_enrich_data_success(data_fixture, mock_llm_response):
    with patch(
        "main.llm_enrichment_function", return_value=mock_llm_response
    ) as mock_llm:
        enriched_data = enrich_data(data_fixture)
        assert enriched_data == mock_llm_response["cleaned_data"]
        mock_llm.assert_called_once_with(data_fixture)


def test_validate_data_success(data_fixture):
    with patch("main.validation_function", return_value=True) as mock_validation:
        is_valid = validate_data(data_fixture)
        assert is_valid is True
        mock_validation.assert_called_once_with(data_fixture)


def test_detect_anomalies(data_fixture):
    anomaly_response = {"anomalies": []}
    with patch(
        "main.anomaly_detection_function", return_value=anomaly_response
    ) as mock_anomaly:
        anomalies = detect_anomalies(data_fixture)
        assert anomalies == anomaly_response["anomalies"]
        mock_anomaly.assert_called_once_with(data_fixture)


def test_api_data_cleaning(data_fixture, mock_llm_response):
    with patch("main.llm_cleaning_function", return_value=mock_llm_response):
        response = client.post("/clean_data", json=data_fixture)
        assert response.status_code == 200
        assert response.json() == mock_llm_response["cleaned_data"]
