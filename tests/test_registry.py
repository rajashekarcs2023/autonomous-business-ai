"""Tests for the agent registry module."""

import os
import json
import unittest
from registry import save_registry, load_registry, get_agent_by_name


class TestRegistry(unittest.TestCase):
    def setUp(self):
        self.test_file = ".agent_registry_test.json"

    def test_load_empty_registry(self):
        result = load_registry()
        self.assertIsInstance(result, dict)

    def test_get_agent_not_found(self):
        result = get_agent_by_name("nonexistent")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
