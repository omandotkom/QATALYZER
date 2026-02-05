# Technical Architecture Document
## QATALYZER - AI-Powered E2E Testing Platform

---

## 1. High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              CLIENT LAYER                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │   Web App    │  │   CLI Tool   │  │   VS Code    │  │   Chrome     │    │
│  │  (Next.js)   │  │   (Node.js)  │  │  Extension   │  │  Extension   │    │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘    │
└─────────┼─────────────────┼─────────────────┼─────────────────┼────────────┘
          │                 │                 │                 │
          └─────────────────┴────────┬────────┴─────────────────┘
                                     │
                              ┌──────▼──────┐
                              │  API Server  │
                              │  (Fastify)   │
                              └──────┬──────┘
                                     │
┌────────────────────────────────────┼──────────────────────────────────────┐
│                         BACKEND LAYER                                     │
├────────────────────────────────────┼──────────────────────────────────────┤
│  ┌─────────────────────────────┐   │   ┌─────────────────────────────┐   │
│  │     Application Services    │   │   │      AI/ML Services         │   │
│  │  ┌───────────────────────┐  │   │   │  ┌───────────────────────┐  │   │
│  │  │   Test Orchestrator   │  │   │   │  │  NLP Parser Service   │  │   │
│  │  │   (Node.js/Fastify)   │◄─┼───┼───┼─►│   (Python/FastAPI)    │  │   │
│  │  └───────────────────────┘  │   │   │  └───────────────────────┘  │   │
│  │  ┌───────────────────────┐  │   │   │  ┌───────────────────────┐  │   │
│  │  │   User Management     │  │   │   │  │  Agentic AI Engine    │  │   │
│  │  │   (Auth/JWT)          │  │   │   │  │   (Python/PyTorch)    │  │   │
│  │  └───────────────────────┘  │   │   │  └───────────────────────┘  │   │
│  │  ┌───────────────────────┐  │   │   │  ┌───────────────────────┐  │   │
│  │  │   Collaboration Hub   │  │   │   │  │  Self-Healing Engine  │  │   │
│  │  │   (Socket.io)         │  │   │   │  │   (Node.js/Python)    │  │   │
│  │  └───────────────────────┘  │   │   │  └───────────────────────┘  │   │
│  │  ┌───────────────────────┐  │   │   │  ┌───────────────────────┐  │   │
│  │  │   Reporting Service   │  │   │   │  │   Vision AI Service   │  │   │
│  │  │   (Node.js)           │  │   │   │  │   (Python/OpenCV)     │  │   │
│  │  └───────────────────────┘  │   │   │  └───────────────────────┘  │   │
│  └─────────────────────────────┘   │   └─────────────────────────────┘   │
│                                     │                                     │
│  ┌─────────────────────────────┐   │   ┌─────────────────────────────┐   │
│  │   Execution Services        │   │   │   Integration Services      │   │
│  │  ┌───────────────────────┐  │   │   │  ┌───────────────────────┐  │   │
│  │  │   Local Runner        │  │   │   │  │   CI/CD Webhooks      │  │   │
│  │  │   (Node.js/Playwright)│  │   │   │  │   (GitHub/GitLab)     │  │   │
│  │  └───────────────────────┘  │   │   │  └───────────────────────┘  │   │
│  │  ┌───────────────────────┐  │   │   │  ┌───────────────────────┐  │   │
│  │  │   Cloud Runner        │  │   │   │  │   Figma Integration   │  │   │
│  │  │   (Docker/K8s)        │  │   │   │  │   (Figma API)         │  │   │
│  │  └───────────────────────┘  │   │   │  └───────────────────────┘  │   │
│  └─────────────────────────────┘   │   └─────────────────────────────┘   │
└────────────────────────────────────┼─────────────────────────────────────┘
                                     │
┌────────────────────────────────────┼─────────────────────────────────────┐
│                         DATA LAYER (SIMPLIFIED)                         │
├────────────────────────────────────┼─────────────────────────────────────┤
│                                                                      │
│   ┌────────────────────────────────────────────────────────────────┐ │
│   │                  POSTGRESQL (SINGLE DATABASE)                   │ │
│   │  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐  │ │
│   │  │ Relational   │  │ JSONB Logs   │  │ Vector (pgvector)    │  │ │
│   │  │   Data       │  │              │  │ for Self-Healing     │  │ │
│   │  └──────────────┘  └──────────────┘  └──────────────────────┘  │ │
│   │                                                                 │ │
│   │  Extensions: pgvector (vectors), pg_trgm (search)               │ │
│   └────────────────────────────────────────────────────────────────┘ │
│                                                                      │
│   ┌────────────────────────────────────────────────────────────────┐ │
│   │                      FILE STORAGE                               │ │
│   │              S3 / MinIO (Screenshots, Videos)                   │ │
│   └────────────────────────────────────────────────────────────────┘ │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

---

## 2. Why Single Database (PostgreSQL Only)?

### Philosophy: Simplicity & Cost

| Before (Over-engineered) | After (Simplified) |
|--------------------------|-------------------|
| PostgreSQL + MongoDB + Redis | **PostgreSQL only** |
| 3 services to manage | **1 service** |
| Complex data pipeline | Simple & straightforward |
| $50+/month infrastructure | **$10/month infrastructure** |

### How PostgreSQL Handles Everything

| Requirement | PostgreSQL Solution |
|-------------|---------------------|
| **Relational data** (users, tests) | Standard tables with foreign keys |
| **Flexible logs** (execution logs) | JSONB columns |
| **Full-text search** | tsvector + GIN indexes |
| **Vector similarity** (self-healing) | pgvector extension |
| **Caching** | In-memory (Node.js) or temporary tables |

---

## 3. AI Provider Strategy

### 3.1 Overview: Hybrid AI Model (Managed + Optional BYOK)

QATALYZER menggunakan pendekatan **hybrid** untuk AI services:

```
┌─────────────────────────────────────────────────────────────────┐
│                    AI PROVIDER LAYER                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │           MANAGED AI (Default - Phase 1)                  │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────┐   │   │
│  │  │   OpenAI    │  │  Anthropic  │  │ Azure OpenAI    │   │   │
│  │  │   GPT-4     │  │    Claude   │  │ (Enterprise)    │   │   │
│  │  └─────────────┘  └─────────────┘  └─────────────────┘   │   │
│  │                                                           │   │
│  │  • Kami manage API keys & cost                           │   │
│  │  • User bayar flat fee (termasuk di subscription)        │   │
│  │  • Optimized dengan caching & request batching           │   │
│  │  • Custom fine-tuned models untuk domain testing         │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │           OPTIONAL BYOK (Phase 2 - Enterprise)            │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────┐   │   │
│  │  │  User's     │  │  User's     │  │  User's         │   │   │
│  │  │  OpenAI Key │  │  Anthropic  │  │  Azure OpenAI   │   │   │
│  │  │             │  │  Key        │  │  Private        │   │   │
│  │  └─────────────┘  └─────────────┘  └─────────────────┘   │   │
│  │                                                           │   │
│  │  • User pakai API key sendiri                            │   │
│  │  • Data tidak melalui infrastructure kami                │   │
│  │  • Potongan harga 30-50% dari plan biasa                 │   │
│  │  • Untuk requirement compliance & privacy                │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 3.2 Why Non-BYOK untuk Phase 1?

| Aspek | Benefit |
|-------|---------|
| **User Experience** | Plug & play, tidak perlu setup API key |
| **Cost Optimization** | Kami bisa batch requests, caching, model routing |
| **Custom Models** | IndoBERT fine-tuned untuk Bahasa Indonesia |
| **Predictable Pricing** | User tidak kaget dengan bill AI yang fluktuatif |
| **Fallback Strategy** | Multi-provider (OpenAI ↓ → Claude ↓ → Local Model) |

### 3.3 BYOK untuk Enterprise (Phase 2)

**Use Cases:**
- 🏦 **Bank/Fintech**: Data sensitif tidak boleh keluar
- 🏥 **Healthcare**: HIPAA compliance
- 🏛️ **Government**: Data sovereignity requirements
- 💰 **High Volume**: Enterprise dengan >1M requests/bulan lebih murah BYOK

**Implementation:**
```python
# AI Gateway dengan BYOK support
class AIGateway:
    def __init__(self, org_config: OrganizationConfig):
        self.byok_enabled = org_config.byok_enabled
        self.provider_keys = org_config.provider_api_keys
        
    async def generate(self, prompt: str, model: str):
        if self.byok_enabled and model in self.provider_keys:
            # Route ke provider user
            return await self.call_provider_with_key(model, self.provider_keys[model])
        else:
            # Gunakan managed AI (our keys)
            return await self.call_managed_provider(model)
```

### 3.4 Local/On-premise AI (Future)

Untuk organization yang ingin **100% offline**:
- Self-hosted LLM (Llama 2/3, Mistral)
- On-premise deployment
- Private cloud option

---

## 4. Core Services

### 4.1 NLP Parser Service
**Tech Stack**: Python, FastAPI, Transformers (Hugging Face)

**Responsibilities**:
- Parse natural language commands (Bahasa Indonesia & English)
- Convert ke Playwright actions
- Support custom vocabulary per organization

**Architecture**:
```python
# Pseudo-code architecture
class NLPParserService:
    def __init__(self):
        self.id_tokenizer = IndoBERTTokenizer()
        self.en_tokenizer = BertTokenizer()
        self.command_classifier = CommandClassifier()
        self.entity_extractor = EntityExtractor()
    
    async def parse(self, text: str, language: str) -> ParsedCommand:
        # 1. Detect language if not specified
        # 2. Tokenize
        # 3. Classify command type
        # 4. Extract entities (element names, values, etc.)
        # 5. Map to Playwright actions
        pass
```

**Model Architecture**:
- Base: IndoBERT (indobenchmark/indobert-base-p1) untuk Bahasa Indonesia
- Base: BERT-base untuk English
- Fine-tuned untuk domain testing commands

### 4.2 Agentic AI Engine
**Tech Stack**: Python, PyTorch, LangChain, Playwright

**Responsibilities**:
- Autonomous application exploration
- Test case generation
- Risk prediction
- Continuous learning

**Components**:
```
Agentic AI Engine
├── Discovery Agent
│   ├── URL Crawler
│   ├── Form Detector
│   ├── Flow Analyzer
│   └── State Machine Builder
├── Test Generation Agent
│   ├── Critical Path Generator
│   ├── Edge Case Detector
│   └── Test Optimizer
├── Execution Agent
│   ├── Action Planner
│   ├── Self-Healing Module
│   └── Result Analyzer
└── Learning Agent
    ├── Pattern Recognizer
    ├── Failure Analyzer
    └── Model Updater
```

### 4.3 Self-Healing Engine
**Tech Stack**: Node.js, OpenCV, Playwright

**Healing Strategies** (priority order):
1. **Attribute Matching**: Cari element dengan atribut yang sama
2. **Text Content**: Cari element dengan teks yang sama
3. **DOM Heuristics**: Cari element dengan struktur DOM serupa
4. **Vector Similarity**: Semantic matching dengan pgvector

```javascript
class SelfHealingEngine {
  async heal(brokenSelector, page, context) {
    // 1. Get element snapshot before break
    // 2. Query PostgreSQL untuk similar elements (pgvector)
    // 3. Rank candidates dengan similarity score
    // 4. Return best match
  }
}
```

### 4.4 Collaboration Hub
**Tech Stack**: Node.js, Socket.io, In-Memory Store

**Features**:
- Real-time cursor sync (< 100ms latency)
- Shared browser state
- Annotation layer
- Voice signaling (WebRTC)

**Note**: Tidak pakai Redis, pakai in-memory store untuk MVP.

---

## 5. Database Schema (PostgreSQL Only)

### 5.1 Core Tables

```sql
-- Enable extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgvector";

-- Users & Organizations
CREATE TABLE organizations (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    plan VARCHAR(50) DEFAULT 'free',
    settings JSONB DEFAULT '{}',
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255),
    org_id UUID REFERENCES organizations(id),
    role VARCHAR(50) DEFAULT 'member',
    preferences JSONB DEFAULT '{}'
);

-- Test Suites & Cases
CREATE TABLE test_suites (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    org_id UUID REFERENCES organizations(id),
    name VARCHAR(255) NOT NULL,
    description TEXT,
    created_by UUID REFERENCES users(id)
);

CREATE TABLE test_cases (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    suite_id UUID REFERENCES test_suites(id),
    name VARCHAR(255) NOT NULL,
    description TEXT,
    commands JSONB NOT NULL,           -- Natural language commands
    compiled_script TEXT,               -- Compiled Playwright script
    tags TEXT[],
    priority INTEGER DEFAULT 3,
    created_by UUID REFERENCES users(id),
    version INTEGER DEFAULT 1
);
```

### 5.2 Execution Tables (JSONB for Flexibility)

```sql
-- Test Executions
CREATE TABLE test_executions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    test_id UUID REFERENCES test_cases(id),
    status VARCHAR(50), -- pending, running, passed, failed
    triggered_by UUID REFERENCES users(id),
    execution_mode VARCHAR(50), -- local, cloud
    
    -- Results
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    duration_ms INTEGER,
    
    -- Artifacts
    screenshot_urls TEXT[],
    video_url TEXT,
    logs JSONB,              -- Flexible execution logs
    error_message TEXT,
    healing_attempts JSONB,
    
    -- Environment info
    browser VARCHAR(50),
    viewport VARCHAR(50),
    url TEXT
);

-- Detailed Execution Logs (JSONB)
CREATE TABLE execution_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    execution_id UUID REFERENCES test_executions(id),
    step_number INTEGER,
    timestamp TIMESTAMP DEFAULT NOW(),
    level VARCHAR(20), -- info, warn, error, debug
    
    -- Command details
    command_raw TEXT,
    command_parsed JSONB,
    command_action TEXT,
    
    -- Element details
    element_selector TEXT,
    element_type TEXT,
    element_attributes JSONB,
    screenshot_path TEXT,
    
    -- Result
    result_success BOOLEAN,
    result_duration_ms INTEGER,
    result_error JSONB,
    result_output JSONB,
    
    healing_attempted BOOLEAN,
    healing_result JSONB
);

-- Index untuk query logs
CREATE INDEX idx_execution_logs_execution ON execution_logs(execution_id);
CREATE INDEX idx_execution_logs_timestamp ON execution_logs(timestamp);
```

### 5.3 Vector Table (pgvector for Self-Healing)

```sql
-- Element Embeddings untuk Self-Healing
CREATE TABLE element_embeddings (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    org_id UUID REFERENCES organizations(id),
    test_id UUID REFERENCES test_cases(id),
    execution_id UUID REFERENCES test_executions(id),
    
    -- Element metadata
    element_name TEXT,
    tag_name TEXT,
    text_content TEXT,
    aria_label TEXT,
    xpath TEXT,
    css_selector TEXT,
    
    -- Vector embedding (768 dimensi dari IndoBERT)
    semantic_embedding vector(768),
    
    -- Page context
    page_url TEXT,
    viewport VARCHAR(50),
    
    -- Bounding box untuk visual reference
    bounding_box JSONB, -- {x, y, width, height}
    
    created_at TIMESTAMP DEFAULT NOW()
);

-- Index untuk similarity search (IVFFlat untuk performance)
CREATE INDEX idx_element_embeddings_semantic 
ON element_embeddings 
USING ivfflat (semantic_embedding vector_cosine_ops);

-- Index untuk query berdasarkan test
CREATE INDEX idx_element_embeddings_test ON element_embeddings(test_id);
```

### 5.4 AI Insights & Cache

```sql
-- AI-Generated Insights
CREATE TABLE ai_insights (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    org_id UUID REFERENCES organizations(id),
    type VARCHAR(50), -- risk_prediction, coverage_gap, etc.
    data JSONB NOT NULL,
    confidence FLOAT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Simple Cache (optional, bisa juga pakai in-memory)
CREATE TABLE cache (
    key VARCHAR(255) PRIMARY KEY,
    value JSONB NOT NULL,
    expires_at TIMESTAMP NOT NULL
);

CREATE INDEX idx_cache_expires ON cache(expires_at);
```

---

## 6. API Design

### 6.1 REST API Endpoints

```yaml
# Test Management
POST   /api/v1/tests
GET    /api/v1/tests
GET    /api/v1/tests/:id
PUT    /api/v1/tests/:id
DELETE /api/v1/tests/:id

# Test Execution
POST   /api/v1/tests/:id/execute
GET    /api/v1/executions/:id
GET    /api/v1/executions/:id/logs
GET    /api/v1/executions/:id/screenshots

# AI Features
POST   /api/v1/ai/generate-tests      # Generate from URL
POST   /api/v1/ai/explain-failure     # AI explanation of test failure
POST   /api/v1/ai/heal-test           # Attempt to fix broken test
GET    /api/v1/ai/insights            # Get AI-generated insights

# Collaboration
POST   /api/v1/sessions               # Create collaboration session
GET    /api/v1/sessions/:id
POST   /api/v1/sessions/:id/join
POST   /api/v1/sessions/:id/annotate

# Organizations
GET    /api/v1/org/settings
PUT    /api/v1/org/settings
GET    /api/v1/org/usage
```

### 6.2 WebSocket Events

```javascript
// Collaboration Events
{
  // Cursor tracking
  "cursor:move": { user_id, x, y, timestamp },
  
  // Browser actions
  "browser:navigate": { url },
  "browser:click": { x, y, selector },
  "browser:input": { selector, value },
  
  // Annotation
  "annotation:create": { type, coordinates, text },
  "annotation:delete": { annotation_id },
  
  // Voice signaling (WebRTC)
  "voice:offer": { sdp },
  "voice:answer": { sdp },
  "voice:ice-candidate": { candidate }
}
```

---

## 7. Security Architecture

### 7.1 Authentication & Authorization
- **Auth**: JWT with refresh tokens
- **OAuth2**: Google, GitHub, GitLab integration
- **SSO**: SAML 2.0 untuk Enterprise
- **RBAC**: Admin, Editor, Viewer roles

### 7.2 Data Security
- Encryption at rest: AES-256
- Encryption in transit: TLS 1.3
- Secret management: Environment variables (MVP) / HashiCorp Vault (Enterprise)
- PII masking: Automatic di logs & screenshots

### 7.3 Execution Security (Cloud)
- Isolated containers per test execution
- Network isolation
- Ephemeral environments (destroy after use)
- No persistent storage di runner

---

## 8. Deployment Architecture

### 8.1 Local Development (Simplified)

```yaml
# docker-compose.yml - SIMPLIFIED!
version: '3.8'
services:
  # 1. PostgreSQL with pgvector (single database)
  postgres:
    image: ankane/pgvector:latest
    environment:
      POSTGRES_USER: qatalyzer
      POSTGRES_PASSWORD: password
      POSTGRES_DB: qatalyzer
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  # 2. API Server
  api:
    build: ./services/api
    environment:
      - DATABASE_URL=postgresql://qatalyzer:password@postgres:5432/qatalyzer
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    ports:
      - "4000:4000"
    depends_on:
      - postgres

  # 3. AI Services
  ai-services:
    build: ./services/ai-services
    environment:
      - DATABASE_URL=postgresql://qatalyzer:password@postgres:5432/qatalyzer
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    ports:
      - "5000:5000"
    depends_on:
      - postgres

  # 4. Web Dashboard
  web:
    build: ./apps/web
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=http://localhost:4000

volumes:
  postgres_data:
```

**Tidak ada Redis, tidak ada MongoDB, hanya PostgreSQL!**

### 8.2 Ultra-Simple Local (SQLite untuk Development)

```yaml
# Untuk development individu tanpa Docker
version: '3.8'
services:
  api:
    build: ./services/api
    environment:
      - DATABASE_URL=sqlite:./qatalyzer.db  # Zero setup!
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    ports:
      - "4000:4000"

  web:
    build: ./apps/web
    ports:
      - "3000:3000"
```

### 8.3 Production (Kubernetes)

```yaml
# Namespace: qatalyzer-prod
# 
# Services:
# - Web: Next.js (3 replicas)
# - API: Node.js (5 replicas)
# - AI: Python (3 replicas)
# - Runner: Auto-scaling (1-100 pods)
#
# Infrastructure:
# - EKS/GKE cluster
# - RDS PostgreSQL (Managed) / Cloud SQL
# - S3 for artifacts
# - CloudFront CDN
```

---

## 9. Technology Stack Summary (Simplified)

| Layer | Technology | Justification |
|-------|------------|---------------|
| **Frontend** | Next.js 14, Tailwind CSS, TypeScript | SSR, great DX |
| **Backend API** | Fastify (Node.js) | High performance |
| **AI/ML** | Python, FastAPI, PyTorch | Rich ML ecosystem |
| **Browser Automation** | Playwright | Modern, reliable |
| **Database** | **PostgreSQL + pgvector** | Single database, simple |
| **File Storage** | S3 / MinIO | Object storage |
| **Infrastructure** | Docker | Simple deployment |

### Removed (Not Needed for MVP):
- ❌ MongoDB
- ❌ Redis
- ❌ Elasticsearch
- ❌ ClickHouse
- ❌ RabbitMQ

---

*Document Version: 1.2*
*Last Updated: 2026-02-05*
