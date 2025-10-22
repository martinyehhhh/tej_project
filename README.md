# TEJ Announcement Service

This project ingests announcement feeds from the Taiwan Stock Exchange, classifies them, and stores the
results in MySQL. The service exposes a FastAPI backend that can later integrate AI-assisted classifiers
and formatting pipelines.

## Features
- Fetch announcements from the TSE XML feed and parse required fields.
- Classify announcements using keyword rules with an interface ready for future AI models.
- Format selected announcement types into templates before persisting them.
- Provide REST endpoints for listing and creating announcements.

## Project Structure
```
app/
├── api/                  # FastAPI routers and endpoints
├── classification/       # Keyword rules and classifier helpers
├── core/                 # Database, models, repositories, scheduler
├── formatting/           # Jinja templates and formatter utilities
├── ingestion/            # Fetcher, parser, and ingestion pipeline
└── schemas/              # Pydantic models shared across layers
config/                   # Settings and logging configuration
migrations/               # Alembic migrations (future use)
scripts/                  # Helper scripts (scheduler entry point)
tests/                    # Unit tests for parsing, classification, formatting
```

## Getting Started

### Requirements
- Python 3.11+
- MySQL 8+

### Installation
1. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -U pip
   pip install -e .
   ```

2. Set the required environment variables (or create a `.env` file):
   ```env
   MYSQL_DSN=mysql+asyncmy://user:password@localhost:3306/tej
   TSE_ANNOUNCEMENTS_URL=https://www.twse.com.tw/rwd/en/announcement
   ```

3. Run database migrations (Alembic scaffolding will be added in subsequent iterations).

4. Start the development server:
   ```bash
   uvicorn app.main:app --reload
   ```

### Running Tests
```bash
pytest
```

## GitHub Flow
1. Create a feature branch from `main`.
2. Commit changes to the branch with clear messages.
3. Open a pull request targeting `main` and request review.
4. After approval and successful checks, squash merge the branch into `main`.
5. Delete the merged branch to keep the repository clean.

## License
MIT
