# Instagram Growth Intelligence Agent

AI-powered Instagram analytics platform that explains why content performs.

## Features
- Instagram insights import
- AI hook analysis
- Reel transcript extraction
- Pattern detection
- Strategic content recommendations

## Stack
- FastAPI
- PostgreSQL
- Redis
- Celery
- OpenAI
- Whisper
- Next.js

## Quick Start

```bash
docker-compose up --build
```

Backend:

```bash
uvicorn app.main:app --reload
```

Worker:

```bash
celery -A app.workers.celery_worker worker --loglevel=info
```
