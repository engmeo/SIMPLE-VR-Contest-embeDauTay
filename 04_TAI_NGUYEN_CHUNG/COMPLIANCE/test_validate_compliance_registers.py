import unittest
from validate_compliance_registers import validate

class ComplianceRegisterTests(unittest.TestCase):
    def test_registers_are_structurally_consistent(self):
        self.assertEqual(validate(), [])

if __name__ == "__main__":
    unittest.main()
