import unittest
from validate_t010_contract import validate

class T010ContractTests(unittest.TestCase):
    def test_design_files_are_structurally_consistent(self):
        self.assertEqual(validate(), [])

if __name__ == "__main__":
    unittest.main()
