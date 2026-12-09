import unittest
from validate_t008_review_plan import validate

class T008ReviewPlanTests(unittest.TestCase):
    def test_eight_world_plan_is_structurally_valid(self):
        self.assertEqual(validate(), [])

if __name__ == "__main__":
    unittest.main()
