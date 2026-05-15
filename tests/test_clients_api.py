from decimal import Decimal


def build_payload(**overrides) -> dict:
    payload = {
        "code": "CLT-2026-00001",
        "company_name": "Northwind Sales",
        "contact_email": "ops@northwind.example",
        "phone": "+7 999 111 22 33",
        "industry": "Retail",
        "status": "qualified",
        "annual_revenue": "650000.00",
        "lead_source": "referral",
        "account_manager": "Elena Petrova",
        "notes": "Key B2B account.",
    }
    payload.update(overrides)
    return payload


def test_create_client_returns_201(client, api_headers) -> None:
    response = client.post("/clients", json=build_payload(), headers=api_headers)

    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["company_name"] == "Northwind Sales"
    assert body["health_score"] >= 50


def test_list_clients_and_read_by_id(client, api_headers) -> None:
    created = client.post("/clients", json=build_payload(), headers=api_headers).json()

    list_response = client.get("/clients")
    get_response = client.get(f"/clients/{created['id']}")

    assert list_response.status_code == 200
    assert len(list_response.json()) == 1
    assert get_response.status_code == 200
    assert get_response.json()["code"] == "CLT-2026-00001"


def test_update_client_changes_fields_and_recalculates_score(client, api_headers) -> None:
    created = client.post("/clients", json=build_payload(), headers=api_headers).json()

    response = client.put(
        f"/clients/{created['id']}",
        json={"status": "customer", "annual_revenue": "1200000.00"},
        headers=api_headers,
    )

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "customer"
    assert Decimal(body["annual_revenue"]) == Decimal("1200000.00")
    assert body["health_score"] > created["health_score"]


def test_delete_client_returns_204_and_resource_disappears(client, api_headers) -> None:
    created = client.post("/clients", json=build_payload(), headers=api_headers).json()

    delete_response = client.delete(f"/clients/{created['id']}", headers=api_headers)
    missing_response = client.get(f"/clients/{created['id']}")

    assert delete_response.status_code == 204
    assert missing_response.status_code == 404


def test_missing_client_returns_404(client) -> None:
    response = client.get("/clients/999")
    assert response.status_code == 404
    assert "was not found" in response.json()["detail"]


def test_invalid_client_payload_returns_422(client, api_headers) -> None:
    response = client.post(
        "/clients",
        json=build_payload(code="BAD", contact_email="wrong", notes="<script>alert(1)</script>"),
        headers=api_headers,
    )

    assert response.status_code == 422


def test_write_endpoints_require_api_key(client) -> None:
    response = client.post("/clients", json=build_payload())
    assert response.status_code == 401


def test_duplicate_client_returns_409(client, api_headers) -> None:
    client.post("/clients", json=build_payload(), headers=api_headers)
    response = client.post(
        "/clients",
        json=build_payload(contact_email="duplicate@northwind.example"),
        headers=api_headers,
    )

    assert response.status_code == 409


def test_empty_update_payload_returns_422(client, api_headers) -> None:
    created = client.post("/clients", json=build_payload(), headers=api_headers).json()
    response = client.put(f"/clients/{created['id']}", json={}, headers=api_headers)
    assert response.status_code == 422

