import json
import tempfile
import unittest
from pathlib import Path
from school_ai_toolkit.quiz import load_questions, grade_answers


class QuizTests(unittest.TestCase):
    def test_load_and_grade(self):
        raw = [{"id": "q1", "prompt": "2 + 2?", "options": ["3", "4"], "answer_index": 1}]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "quiz.json"
            path.write_text(json.dumps(raw), encoding="utf-8")
            questions = load_questions(path)
            self.assertEqual(grade_answers(questions, {"q1": 1})["score"], 1)
            self.assertEqual(grade_answers(questions, {"q1": 0})["score"], 0)
            self.assertEqual(grade_answers(questions, {})["score"], 0)

    def test_rejects_bad_answer_index(self):
        raw = [{"id": "q1", "prompt": "Test?", "options": ["a", "b"], "answer_index": True}]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "quiz.json"
            path.write_text(json.dumps(raw), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_questions(path)


if __name__ == "__main__":
    unittest.main()
