
def test_create_transaction(client):
    payload = {
        "source_account": "NRB000000001",
        "destination_account": "NRB000000002",
        "amount": "1500.50",
        "currency": "NPR"
    }

    response = client.post(
        "/api/v1/transactions",
        json=payload
    )

    assert response.status_code == 201

    data = response.json()

    assert data["amount"] == "1500.50"
    assert data["currency"] == "NPR"
    assert data["status"] == "RECEIVED"


def test_reject_negative_amount(client):
    payload = {
        "source_account": "NRB000000001",
        "destination_account": "NRB000000002",
        "amount": "-100",
        "currency": "NPR"
    }

    response = client.post(
        "/api/v1/transactions",
        json=payload
    )

    assert response.status_code == 422


def test_reject_same_account(client):
    payload = {
        "source_account": "NRB000000001",
        "destination_account": "NRB000000001",
        "amount": "100",
        "currency": "NPR"
    }

    response = client.post(
        "/api/v1/transactions",
        json=payload
    )

    assert response.status_code == 422


def test_get_transactions(client):
    payload = {
        "source_account": "NRB000000001",
        "destination_account": "NRB000000002",
        "amount": "500",
        "currency": "NPR"
    }

    client.post("/api/v1/transactions", json=payload)

    response = client.get("/api/v1/transactions")

    assert response.status_code == 200
    assert len(response.json()) == 1
