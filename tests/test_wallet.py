
"""Cycle 1: Tests for Wallet initialization, validation, and discounts."""

import pytest

from campuspay.exceptions import InvalidProfileError, NegativeBalanceError
from campuspay.wallet import Wallet, calculate_discount


# TEST 1: Valid wallet creation

def test_wallet_creation_valid():
    wallet = Wallet(
        student_id="charlie.epita",
        balance_cents=1500,
        profile="standard"
    )

    assert wallet.student_id == "charlie.epita"
    assert wallet.balance_cents == 1500
    assert wallet.profile == "standard"


# TEST 2: Negative balance must raise an exception

def test_wallet_creation_negative_balance_raises():
    with pytest.raises(NegativeBalanceError):
        Wallet(
            student_id="bad.student",
            balance_cents=-500
        )


# TEST 3: Invalid wallet profile must raise an exception

def test_wallet_creation_invalid_profile_raises():
    with pytest.raises(InvalidProfileError):
        Wallet(
            student_id="bad.profile",
            balance_cents=1000,
            profile="vip"
        )


# TEST 4: Parametrized discount calculations

@pytest.mark.parametrize(
    "amount_cents, profile, expected_discount",
    [
        (1000, "boursier", 200),
        (1555, "boursier", 311),
        (1000, "standard", 0),
        (0, "boursier", 0),
        (0, "standard", 0),
    ],
)
def test_calculate_discount_valid(
    amount_cents,
    profile,
    expected_discount
):
    result = calculate_discount(amount_cents, profile)

    assert result == expected_discount


# TEST 5: Negative purchase amount

def test_calculate_discount_negative_amount_raises():
    with pytest.raises(ValueError, match="negative"):
        calculate_discount(-100, "standard")


# TEST 6: Invalid discount profile

def test_calculate_discount_invalid_profile_raises():
    with pytest.raises(InvalidProfileError):
        calculate_discount(1000, "alumni")
