# Exp Tech Team Coding Test (Python, Flask API-only)

## Instructions

**Format:** a 45 min pair programming session followed by 15 minutes of discussion and feedback.

**Goal:** We'll be creating a new Python (Flask) listing service with API endpoints, pairing with Test Driven Development principles. The listing data model will be:

Listing schema (as used in tests)
- `id`: integer
- `street_address`: string
- `price`: integer, 0..10_000_000_000
- `status`: `for_sale` | `sold` | `expired`
- `city`: string

**Preparation:** Candidate should have a Python 3.11+ development environment set up on their laptop (via `pyenv`, see below) and be prepared to screen share as we work together.

> [!IMPORTANT]
> We're simulating a regular work day so the candidate is allowed to Google anything during the test (we don't expect you to have syntax memorized). If you use an AI assisted workflow (Claude, Cursor, Copilot, etc) be prepared to explain any generated code and why it does or does not work. The most successful candidates share their thoughts as they work, what ideas they have and what they're trying to do.

**Constraints:**
- 45 minutes of coding, 15 minutes of discussion
- Explain your solution as you go
- You may ask for hints if stuck
- API-only, smallest app possible

## Setup

**Prerequisites:**
- [`pyenv`](https://github.com/pyenv/pyenv) installed (`brew install pyenv` on macOS)
- `pyenv-virtualenv` plugin installed (`brew install pyenv-virtualenv`), or use `python -m venv` instead of the virtualenv commands below

```bash
# Install the Python version pinned in .python-version (skips if already installed)
pyenv install --skip-existing

# Create and activate a virtualenv for this project
pyenv virtualenv $(cat .python-version) coding-test-python
pyenv local coding-test-python

pip install -r requirements.txt
```

> [!TIP]
> `pyenv local coding-test-python` writes/updates `.python-version` to point at the virtualenv, so just `cd`-ing into this directory will auto-activate it afterward (with `pyenv-virtualenv`'s shell integration enabled).

Run server:
```bash
python app.py
# then visit http://localhost:8080
# You should see "Flask server running"
```

Run tests (they start failing by design):
```bash
pytest -v
```

> [!TIP]
> Having the app setup and running locally and in an IDE you are comfortable using sets you up for success!

### Starting state
- Request tests are red by design
- No `/hello` or `/listings` routes exist yet

> [!NOTE]
> Keep data in-memory for the exercise.

> [!TIP]
> Keep changes small and focused; write or update tests as you go.
