# python-practice-lab

A practice lab from my Python learning. Course exercises (adapted from a Udemy Python course;
code written and extended by me) with tests, config and error handling added.
**Featured projects** are the most complete.

## Projects
| Project | What it demonstrates | Tests | Status |
|---|---|---|---|
| [file_organizer](projects/file_organizer) | Config-driven rules, dry-run, undo, idempotency | Yes | **Featured** (in progress) |
| [news_app](projects/news_app) | API client, error handling, pandas | Yes | **Featured** (in progress) |
| [calculator](projects/calculator) | Logic/UI separation, input validation | Yes | Done (worked example) |
| [pdf_merger](projects/pdf_merger) | File handling, CLI | Yes | TODO |
| [qr_generator](projects/qr_generator) | Libraries, CLI | Yes | TODO |
| [millionaire_quiz](projects/millionaire_quiz) | Game state, JSON data | Yes | TODO |
| [water_reminder](projects/water_reminder) | Scheduling, notifications | No | TODO |
| [ai_assistant](projects/ai_assistant) | API integration, voice | No | TODO |

## How to run
```
python -m venv .venv
.venv\Scripts\activate            # Mac/Linux: source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
```
Each project has its own README and `requirements.txt`.

## Conventions
- Logic lives in `src/`; the UI or CLI layer is separate, so logic can be tested.
- Dummy data only. No real files, documents or client data anywhere in this repo.
- Secrets live in `.env` (gitignored); `.env.example` shows the names.

## Learning log
See [docs/learning-log.md](docs/learning-log.md).
