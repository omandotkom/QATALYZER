# AGENTS.md
## QATALYZER - AI Agent Instructions

> **TL;DR**: QATALYZER adalah AI-powered end-to-end testing platform. Stack: PostgreSQL + pgvector, Fastify (Node.js), Next.js, Python/FastAPI, Playwright. Single database, local-first.

---

## 1. Project Overview

### What is QATALYZER?
AI-powered testing platform yang memungkinkan non-developer membuat automated test menggunakan **natural language** (Bahasa Indonesia & English).

### Key Differentiators
- 🇮🇩 **Bahasa Indonesia support** (first in market)
- 💻 **Local execution** (free, unlimited)
- 🤖 **Agentic AI** (auto-generate tests)
- 👥 **Real-time collaboration**
- 💰 **10x cheaper** than competitors (testRigor: $1,800/mo → QATALYZER: $29/mo)

### Target Users
- QA Engineers (non-coding)
- Product Managers
- Freelance developers
- Startup teams in Indonesia/ASEAN

---

## 2. Architecture Overview

### Simplified Stack (MVP)
```
Frontend:    Next.js 14 + Tailwind CSS
Backend:     Fastify (Node.js)
AI Services: Python + FastAPI + IndoBERT
Database:    PostgreSQL ONLY (with pgvector)
Browser:     Playwright
```

### What's NOT in Stack (Intentionally Removed)
- ❌ MongoDB (use PostgreSQL JSONB)
- ❌ Redis (use in-memory cache)
- ❌ Elasticsearch (use PostgreSQL tsvector)
- ❌ RabbitMQ (use simple queue)

### Why Single Database?
- Simplicity
- Cost ($10/mo vs $50/mo)
- Easier maintenance
- ACID compliance

---

## 3. Project Structure

```
QATALYZER/
├── apps/
│   ├── web/                 # Next.js 14 (App Router)
│   ├── chrome-extension/    # Manifest V3
│   ├── cli/                 # Node.js CLI tool
│   └── vs-code-extension/   # VS Code plugin
├── services/
│   ├── api/                 # Fastify API (Node.js)
│   ├── ai-services/         # Python + FastAPI
│   └── runner/              # Test execution
├── packages/
│   └── shared-types/        # TypeScript types
├── docs/                    # Documentation
├── architecture/            # Architecture docs
└── roadmap/                 # Roadmap docs
```

---

## 4. Coding Guidelines

### Database (PostgreSQL)
```sql
-- ALWAYS use UUID primary keys
id UUID PRIMARY KEY DEFAULT uuid_generate_v4()

-- Flexible data in JSONB
logs JSONB,
metadata JSONB

-- Vector for self-healing (pgvector)
embedding vector(768)

-- Create index for similarity search
CREATE INDEX idx_vectors ON table USING ivfflat (embedding vector_cosine_ops);
```

### Backend (Fastify + Node.js)
```typescript
// Use strict TypeScript
"strict": true in tsconfig.json

// API Response format
{
  success: boolean,
  data: T,
  error?: { code: string, message: string }
}

// Error handling
try {
  // operation
} catch (err) {
  reply.status(500).send({
    success: false,
    error: { code: 'INTERNAL_ERROR', message: err.message }
  });
}
```

### AI Services (Python + FastAPI)
```python
# Use Pydantic for validation
from pydantic import BaseModel

class ParseRequest(BaseModel):
    text: str
    language: str = "id"  # 'id' or 'en'

# Load IndoBERT once at startup
indobert = None

@app.on_event("startup")
async def load_model():
    global indobert
    indobert = AutoModel.from_pretrained("indobenchmark/indobert-base-p1")
```

### Frontend (Next.js)
```typescript
// Use App Router (Next.js 14)
// app/page.tsx, app/layout.tsx

// Fetch pattern
const { data, error } = useSWR('/api/tests', fetcher);

// Components: Use Server Components by default
// 'use client' only when needed (hooks, browser APIs)
```

---

## 5. Key Features to Implement

### 1. Natural Language Parser (Priority: HIGH)
Convert Bahasa Indonesia commands ke Playwright actions:

```indonesia
# Input (User writes)
klik tombol "Login"
isi "Email" dengan "test@example.com"
pastikan "Dashboard" terlihat

# Output (Parsed)
[
  { action: "click", target: "button", text: "Login" },
  { action: "fill", target: "input", label: "Email", value: "test@example.com" },
  { action: "assert", condition: "visible", target: "text", value: "Dashboard" }
]
```

### 2. Self-Healing Engine (Priority: HIGH)
Ketika UI berubah, cari element dengan similarity matching:

```javascript
// 1. Original selector failed
// 2. Query PostgreSQL: SELECT * FROM element_embeddings 
//    ORDER BY embedding <=> query_embedding LIMIT 5
// 3. Return best match dengan confidence score
```

### 3. Agentic AI Test Generation (Priority: MEDIUM)
AI eksplorasi aplikasi & generate test otomatis:

```python
# Steps:
# 1. Navigate to URL
# 2. Identify all interactive elements (buttons, forms, links)
# 3. Generate test flows (happy path + edge cases)
# 4. Save sebagai test cases
```

---

## 6. Environment Variables

```bash
# Database (REQUIRED)
DATABASE_URL=postgresql://user:pass@localhost:5432/qatalyzer

# AI Services (REQUIRED for Phase 1)
OPENAI_API_KEY=sk-...

# Optional (for BYOK)
ANTHROPIC_API_KEY=sk-...

# App
JWT_SECRET=your-secret
PORT=4000
```

---

## 7. Development Workflow

### Local Setup
```bash
# 1. Start database
docker-compose up -d postgres

# 2. Run migrations
npx prisma migrate dev

# 3. Start services (in separate terminals)
npm run dev:api      # Terminal 1
npm run dev:ai       # Terminal 2
npm run dev:web      # Terminal 3
```

### Testing
```bash
# Unit tests
npm run test:unit

# E2E tests
npm run test:e2e

# Type checking
npm run type-check
```

---

## 8. Important Decisions

### Why Not Use MCP (Microsoft Playwright MCP)?
- Overkill untuk use case testing (khusus)
- Local model + Playwright sudah cukup
- MCP better untuk general web browsing

### Why Not BYOK for Phase 1?
- Simpler UX (plug & play)
- Cost optimization (batching, caching)
- Predictable pricing

### Why Local Execution is Default?
- Free tier yang powerful (differentiator)
- Data privacy (tidak keluar dari PC)
- Low latency

---

## 9. Common Pitfalls to Avoid

### ❌ Don't
- Add more databases (stick to PostgreSQL)
- Use GPU untuk Phase 1 (tidak perlu)
- Over-engineer dengan microservices
- Add Redis untuk cache simple (use in-memory)

### ✅ Do
- Keep it simple (YAGNI principle)
- Optimize untuk local development
- Use JSONB untuk flexible schema
- Cache AI responses untuk reduce cost

---

## 10. Resources

- **IndoBERT**: https://huggingface.co/indobenchmark/indobert-base-p1
- **Playwright**: https://playwright.dev/
- **pgvector**: https://github.com/pgvector/pgvector
- **Fastify**: https://www.fastify.io/
- **Prisma**: https://www.prisma.io/

---

## 11. Questions?

If unsure about:
- **Architecture decision** → Check `architecture/01-TECHNICAL-ARCHITECTURE.md`
- **Feature priority** → Check `docs/01-PRODUCT-REQUIREMENTS.md`
- **Timeline** → Check `roadmap/01-IMPLEMENTATION-ROADMAP.md`

---

*This AGENTS.md is a living document. Update as the project evolves.*
