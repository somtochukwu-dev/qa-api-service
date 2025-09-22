from routes.orders import get_orders

def test_orders_success(client, mocker):
    mocker.patch("routes.orders.get_orders", return_value=[{"id": 99, "item": "Pen"}])
    mocker.patch("routes.orders.random.choice", return_value=False)

    resp = client.get("/orders")
    assert resp.status_code == 200
    assert {"id": 99, "item": "Pen"} in resp.get_json()

def test_orders_failure(client, mocker):
    mocker.patch("routes.orders.random.choice", return_value=True)
    resp = client.get("/orders")
    assert resp.status_code == 503
    assert "error" in resp.get_json()

def test_orders_empty_list(client, mocker):
    mocker.patch("routes.orders.get_orders", return_value=[])
    mocker.patch("routes.orders.random.choice", return_value=False)

    resp = client.get("/orders")
    assert resp.status_code == 200
    assert resp.get_json() == []

def test_get_orders_direct():
    orders = get_orders()
    assert isinstance(orders, list)
    assert {"id": 1, "item": "Book"} in orders
    assert {"id": 2, "item": "Laptop"} in orders
