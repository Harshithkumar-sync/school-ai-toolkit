# School AI Toolkit

Small, independent open-source utilities for educational practice. This repository is **not** the private School AI product and contains no private School AI source code or student data.

## What works today

- Validate multiple-choice quiz questions in a JSON file.
- Grade selected answers and return explanations.
- Use only Python's standard library (Python 3.10+).

This is a starting toolkit, **not an AI model or a textbook-trained system**. Future features such as curriculum document processing and bilingual assistance are ideas, not implemented features.

## Try it

From the repository root on Linux/macOS:

```bash
PYTHONPATH=src python -c 'from school_ai_toolkit import load_questions, grade_answers; q=load_questions("example_quiz.json"); print(grade_answers(q, {"math-01": 1, "science-01": 2}))'
```

On Windows PowerShell:

```powershell
$env:PYTHONPATH="src"
python -c 'from school_ai_toolkit import load_questions, grade_answers; q=load_questions("example_quiz.json"); print(grade_answers(q, {"math-01": 1, "science-01": 2}))'
```

Run tests:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

On PowerShell, first set `$env:PYTHONPATH="src"` and then run `python -m unittest discover -s tests -v`.

## Question format

Each entry in the JSON list has `id`, `prompt`, `options` (two or more choices), `answer_index` (zero-based), and optionally `explanation`.

## Responsible development

Use openly licensed or self-authored example questions. Do not commit private student records, school documents, API keys, or materials without redistribution rights.

## Contributing

Issues and pull requests with improvements and tests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).

## Browser demo

Open `index.html` locally in a browser for an independent JavaScript quiz demo with six original questions, English/Telugu selection, feedback, score and progress. No server is needed. Changing subject or language restarts the quiz. To host it, enable GitHub Pages from Settings → Pages, main branch, root folder.

### Learning tools

The browser demo now supports local aggregate quiz history (clearable), a dark-mode toggle, custom four-option question creation, and JSON import/export (1–200 questions, 500 KB import limit). Custom questions retain their original language. No student names or server storage are required. Export custom banks before closing the page; they are held in memory. Built-in content remains a small sample, not a complete curriculum.

## Learning Studio (v0.4)

Open `studio.html` for a responsive dashboard with 18 original English sample questions across six topics and suggested class levels 8–10. Filter by subject and topic, practice with immediate feedback or test with delayed feedback, review latest incorrect answers, and export or clear browser-local progress. The original bilingual quiz and custom-bank editor remain available separately. Studio analytics retain the most recent 3,000 answers; session count is cumulative. This is not a full verified curriculum or AI-powered tutor. No backend or API key required.
