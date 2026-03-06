"""Tests for token utility."""

import unittest
from unittest.mock import MagicMock, patch


class TestTokenUtils(unittest.TestCase):
    def test_get_or_refresh_token_with_balance(self):
        mock_payments = MagicMock()
        mock_balance = MagicMock()
        mock_balance.is_subscriber = True
        mock_balance.balance = 5
        mock_payments.plans.get_plan_balance.return_value = mock_balance
        mock_payments.x402.get_x402_access_token.return_value = {"accessToken": "test_token"}

        from utils.tokens import get_or_refresh_token
        token = get_or_refresh_token(mock_payments, "plan_123")
        self.assertEqual(token, "test_token")
        mock_payments.plans.order_plan.assert_not_called()


if __name__ == "__main__":
    unittest.main()
