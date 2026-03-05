"""Tests for the discovery client."""

import unittest
from unittest.mock import patch, MagicMock


class TestDiscovery(unittest.TestCase):
    @patch("discover.requests.get")
    def test_discover_agents_returns_dict(self, mock_get):
        mock_response = MagicMock()
        mock_response.json.return_value = {"sellers": [], "buyers": []}
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response

        from discover import discover_agents
        result = discover_agents()
        self.assertIsInstance(result, dict)
        self.assertIn("sellers", result)


if __name__ == "__main__":
    unittest.main()
