"""Tests for the config module."""

import os
import unittest


class TestConfig(unittest.TestCase):
    def test_default_environment(self):
        from config import Config
        self.assertEqual(Config.NVM_ENVIRONMENT, os.getenv("NVM_ENVIRONMENT", "sandbox"))

    def test_default_port(self):
        from config import Config
        self.assertIsInstance(Config.SELLER_PORT, int)
        self.assertEqual(Config.SELLER_PORT, int(os.getenv("SELLER_PORT", "4000")))


if __name__ == "__main__":
    unittest.main()
