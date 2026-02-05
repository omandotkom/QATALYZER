# QATALYZER

> **AI-Powered End-to-End Testing Platform**
> *Analyze. Optimize. Automate.*

## Status

Repository ini sekarang memiliki implementasi fondasi MVP:

- `services/ai-services`: FastAPI NLP parser (Bahasa Indonesia + English) berbasis rule untuk command inti.
- `services/api`: Fastify API gateway dengan endpoint parse yang memanggil AI service.
- `services/runner`: Compiler sederhana parsed command → Playwright test code.
- `packages/shared-types`: Shared types untuk parsed command.

## Quick Start (Foundation)

### 1) Install dependencies

```bash
npm install
pip install -r services/ai-services/requirements.txt
```

### 2) Jalankan AI Service

```bash
python -m uvicorn src.api.main:app --app-dir services/ai-services --reload --port 5000
```

### 3) Jalankan API Service

```bash
npm run dev:api
```

### 4) Test

```bash
npm run test
```

## Endpoint

- `GET /health` (API & AI service)
- `POST /api/v1/nlp/parse`

Contoh payload:

```json
{
  "text": "klik tombol \"Login\"\nisi \"Email\" dengan \"test@example.com\"\npastikan \"Dashboard\" terlihat",
  "language": "id"
}
```
