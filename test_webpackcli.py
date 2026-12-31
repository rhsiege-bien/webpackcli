# test_webpackcli.py
"""
Tests for webpackcli module.
"""

import unittest
from webpackcli import webpackcli

class Testwebpackcli(unittest.TestCase):
    """Test cases for webpackcli class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = webpackcli()
        self.assertIsInstance(instance, webpackcli)
        
    def test_run_method(self):
        """Test the run method."""
        instance = webpackcli()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
