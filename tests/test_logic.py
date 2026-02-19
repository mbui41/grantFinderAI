import unittest

from app import generate_application_draft, recommend_grants, score_grant


class GrantLogicTests(unittest.TestCase):
    def student_profile(self):
        return {
            "name": "Alex",
            "major": "Computer Science",
            "year": "Junior",
            "gpa": 3.6,
            "income": 50000,
            "citizenship": "US Citizen",
            "tags": ["ai", "community", "leadership"],
        }

    def test_score_grant_non_negative(self):
        grant = {
            "min_gpa": 3.0,
            "max_income": 100000,
            "majors": ["Computer Science"],
            "citizenship": ["US Citizen"],
            "tags": ["ai"],
        }
        self.assertGreaterEqual(score_grant(self.student_profile(), grant), 0)

    def test_recommend_grants_returns_ranked_results(self):
        results = recommend_grants(self.student_profile(), top_n=3)
        self.assertEqual(len(results), 3)
        self.assertGreaterEqual(results[0]["match_score"], results[1]["match_score"])

    def test_generate_application_draft_contains_name(self):
        grant = {"name": "Sample Grant"}
        draft = generate_application_draft(self.student_profile(), grant)
        self.assertIn("Alex", draft["personal_statement"])


if __name__ == "__main__":
    unittest.main()
