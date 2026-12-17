# test_cryptonftdiffusion.py
"""
Tests for CryptoNFTDiffusion module.
"""

import unittest
from cryptonftdiffusion import CryptoNFTDiffusion

class TestCryptoNFTDiffusion(unittest.TestCase):
    """Test cases for CryptoNFTDiffusion class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoNFTDiffusion()
        self.assertIsInstance(instance, CryptoNFTDiffusion)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoNFTDiffusion()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
