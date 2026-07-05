# Contributing to WebSynth

Welcome to WebSynth! We are building the next generation of AI-assisted UI synthesis.

## Local Setup
1. Clone the repository.
2. Install Python 3.11 and Node.js 20.
3. Run `npm install` inside `apps/frontend`.
4. Install Python dependencies: `pip install -r requirements.txt` in the root and in all microservices.

## Pull Requests
- All code must pass `flake8` and `mypy` type checks.
- Include unit/integration tests for backend changes.
- Ensure Playwright E2E tests pass for any Next.js UI modifications.
- Create descriptive PR titles and reference issues where applicable.
