import pytest
from order_service import OrderService
from repository import OrderRepository


def test_valid_order():
    repo = OrderRepository()
    service = OrderService(repo)

    result = service.create_order(1, 100)

    assert result["message"] == "Sipariş oluşturuldu"


def test_invalid_user_zero():
    repo = OrderRepository()
    service = OrderService(repo)

    with pytest.raises(ValueError):
        service.create_order(0, 100)


def test_invalid_user_negative():
    repo = OrderRepository()
    service = OrderService(repo)

    with pytest.raises(ValueError):
        service.create_order(-5, 100)


def test_invalid_price_zero():
    repo = OrderRepository()
    service = OrderService(repo)

    with pytest.raises(ValueError):
        service.create_order(1, 0)


def test_invalid_price_negative():
    repo = OrderRepository()
    service = OrderService(repo)

    with pytest.raises(ValueError):
        service.create_order(1, -20)
