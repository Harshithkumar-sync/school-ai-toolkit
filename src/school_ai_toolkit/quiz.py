"""Validate a simple quiz JSON format and grade answers deterministically."""
from dataclasses import dataclass
import json
from pathlib import Path


@dataclass(frozen=True)
class QuizQuestion:
    id: str
    prompt: str
    options: tuple[str, ...]
    answer_index: int
    explanation: str


def load_questions(path: str | Path) -> list[QuizQuestion]:
    """Load questions; fail clearly when the question schema is invalid."""
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValueError("Quiz data must be a list of questions")
    questions = []
    seen_ids = set()
    for i, entry in enumerate(raw):
        if not isinstance(entry, dict):
            raise ValueError(f"Question {i} must be an object")
        qid = entry.get("id")
        prompt = entry.get("prompt")
        options = entry.get("options")
        index = entry.get("answer_index")
        explanation = entry.get("explanation", "")
        if not isinstance(qid, str) or not qid.strip() or qid in seen_ids:
            raise ValueError(f"Question {i} has an empty or repeated id")
        if not isinstance(prompt, str) or not prompt.strip():
            raise ValueError(f"Question {qid} requires prompt")
        if not isinstance(options, list) or len(options) < 2 or any(not isinstance(x, str) or not x.strip() for x in options):
            raise ValueError(f"Question {qid} requires at least two non-empty options")
        if type(index) is not int or not 0 <= index < len(options):
            raise ValueError(f"Question {qid} has an invalid answer_index")
        if not isinstance(explanation, str):
            raise ValueError(f"Question {qid} requires a string explanation")
        questions.append(QuizQuestion(qid, prompt, tuple(options), index, explanation))
        seen_ids.add(qid)
    return questions


def grade_answers(questions: list[QuizQuestion], answers: dict[str, int]) -> dict:
    """Return results; unanswered and invalid answers are marked incorrect."""
    details = []
    for q in questions:
        supplied = answers.get(q.id)
        correct = type(supplied) is int and supplied == q.answer_index
        details.append({"id": q.id, "correct": correct,
                        "correct_answer": q.options[q.answer_index],
                        "explanation": q.explanation})
    score = sum(d["correct"] for d in details)
    return {"score": score, "total": len(questions), "results": details}
