import unittest
from database import calculate_skill_match

class SkillMatchTests(unittest.TestCase):
    def test_half_of_required_terms(self):
        self.assertEqual(calculate_skill_match("Python SQL teamwork", "Python, SQL, HTML, CSS"), 50.0)

    def test_all_required_terms(self):
        self.assertEqual(calculate_skill_match("Python HTML CSS", "Python, HTML, CSS"), 100.0)

    def test_no_overlap(self):
        self.assertEqual(calculate_skill_match("Accounting finance", "Python, SQL"), 0.0)

    def test_empty_required_skills(self):
        self.assertEqual(calculate_skill_match("Python SQL", ""), 0.0)

if __name__ == "__main__":
    unittest.main()
