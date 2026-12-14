from unittest.mock import Mock

from hyperliquid.exchange import Exchange


def test_hyperp_order_delegates_to_standard_perp_order():
    exchange = object.__new__(Exchange)
    exchange.order = Mock(return_value={"status": "ok"})
    order_type = {"limit": {"tif": "Gtc"}}

    result = exchange.hyperp_order(
        name="ABC-USD",
        is_buy=True,
        sz=2.5,
        limit_px=12.3,
        order_type=order_type,
        reduce_only=True,
    )

    assert result == {"status": "ok"}
    exchange.order.assert_called_once_with(
        name="ABC-USD",
        is_buy=True,
        sz=2.5,
        limit_px=12.3,
        order_type=order_type,
        reduce_only=True,
        cloid=None,
        builder=None,
    )
