
import pytest

from app.services.tools import calculate_payout


def test_calculate_payout():
    result = calculate_payout.invoke({
        "repair_cost": 3000,
        "deductible": 500
    })

    assert result["estimated_insurer_payment"] == 2500
    assert result["customer_payment"] == 500


def test_repair_below_deductible():
    result = calculate_payout.invoke({
        "repair_cost": 300,
        "deductible": 500
    })

    assert result["estimated_insurer_payment"] == 0
    assert result["customer_payment"] == 300


def test_negative_repair_cost():
    with pytest.raises(ValueError):
        calculate_payout.invoke({
            "repair_cost": -3000,
            "deductible": 500
        })
