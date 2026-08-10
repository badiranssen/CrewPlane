# test_crewplane.py
"""
Tests for CrewPlane module.
"""

import unittest
from crewplane import CrewPlane

class TestCrewPlane(unittest.TestCase):
    """Test cases for CrewPlane class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CrewPlane()
        self.assertIsInstance(instance, CrewPlane)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CrewPlane()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
