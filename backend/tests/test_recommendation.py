import json
import unittest

from app import app, progress_entries, use_sklearn, scaler, model


class RecommendationEndpointTests(unittest.TestCase):
    """Verify the recommendation endpoint returns model-driven suggestions when scikit-learn is available."""

    def setUp(self):
        self.client = app.test_client()
        app.config["TESTING"] = True
        progress_entries.clear()

    def tearDown(self):
        progress_entries.clear()

    def _post_progress(self, grade: str, accuracy: float, time_spent: float, topic: str):
        payload = {
            "accuracy": accuracy,
            "time": time_spent,
            "category": topic,
            "activity": "quiz",
            "grade": grade,
            "topic": topic,
            "user_id": 1,
        }
        response = self.client.post(
            "/api/progress",
            data=json.dumps(payload),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200, response.data)

    @unittest.skipUnless(use_sklearn and model is not None and scaler is not None, "scikit-learn model unavailable in this environment")
    def test_recommendation_uses_model_when_sklearn_available(self):
        """A recent progress entry should trigger the ML-based recommendation path."""
        self._post_progress(grade="lkg", accuracy=0.8, time_spent=150, topic="numbers")

        response = self.client.get("/api/recommend/lkg")
        self.assertEqual(response.status_code, 200)

        data = response.get_json()
        self.assertIsNotNone(data)
        self.assertEqual(data.get("grade"), "lkg")
        self.assertEqual(data.get("reason"), "model")
        self.assertIn(data.get("activity"), {"flashcards", "quiz", "game"})
        self.assertIsInstance(data.get("topic"), str)


if __name__ == "__main__":
    unittest.main()