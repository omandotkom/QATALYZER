# Project Structure
## QATALYZER - Directory Layout

```
QATALYZER/
├── 📁 apps/
│   ├── 📁 web/                          # Next.js Web Dashboard
│   │   ├── app/                         # App Router (Next.js 14)
│   │   ├── components/                  # React Components
│   │   ├── hooks/                       # Custom React Hooks
│   │   ├── lib/                         # Utilities
│   │   ├── styles/                      # Global Styles
│   │   └── package.json
│   │
│   ├── 📁 chrome-extension/             # Chrome Extension (Manifest V3)
│   │   ├── src/
│   │   │   ├── background/              # Service Worker
│   │   │   ├── content/                 # Content Script
│   │   │   ├── popup/                   # Popup UI
│   │   │   ├── recorder/                # Recording Engine
│   │   │   └── shared/                  # Shared utilities
│   │   ├── manifest.json
│   │   └── package.json
│   │
│   ├── 📁 cli/                          # CLI Tool (Node.js)
│   │   ├── src/
│   │   │   ├── commands/                # CLI Commands
│   │   │   ├── runners/                 # Local Test Runners
│   │   │   └── utils/
│   │   ├── bin/
│   │   └── package.json
│   │
│   └── 📁 vs-code-extension/            # VS Code Extension
│       ├── src/
│       ├── package.json
│       └── README.md
│
├── 📁 services/
│   ├── 📁 api/                          # Main API (Fastify)
│   │   ├── src/
│   │   │   ├── modules/
│   │   │   │   ├── auth/                # Authentication
│   │   │   │   ├── tests/               # Test Management
│   │   │   │   ├── executions/          # Test Execution
│   │   │   │   ├── organizations/       # Org & User Management
│   │   │   │   └── collaborations/      # Real-time Collaboration
│   │   │   ├── plugins/                 # Fastify Plugins
│   │   │   ├── utils/
│   │   │   └── app.ts
│   │   ├── tests/
│   │   └── package.json
│   │
│   ├── 📁 ai-services/                  # AI/ML Services (Python)
│   │   ├── src/
│   │   │   ├── nlp/                     # NLP Parser
│   │   │   │   ├── indobert_model.py    # IndoBERT for Bahasa Indonesia
│   │   │   │   └── parser.py
│   │   │   ├── agentic/                 # Agentic AI Engine
│   │   │   │   └── generator.py
│   │   │   └── api/                     # FastAPI App
│   │   │       └── main.py
│   │   └── requirements.txt
│   │
│   ├── 📁 runner/                       # Test Runner Service
│   │   ├── src/
│   │   │   ├── compiler/                # NL → Playwright Compiler
│   │   │   ├── executor/                # Test Executor
│   │   │   ├── self-healing/            # Self-Healing Engine
│   │   │   └── reporters/               # Report Generators
│   │   └── package.json
│   │
│   └── 📁 collaboration/                # Collaboration Hub
│       ├── src/
│       │   ├── websocket/               # Socket.io Server
│       │   ├── session/                 # Session Manager
│       │   └── signaling/               # WebRTC Signaling
│       └── package.json
│
├── 📁 packages/
│   ├── 📁 shared-types/                 # Shared TypeScript Types
│   │   ├── src/
│   │   └── package.json
│   │
│   ├── 📁 shared-utils/                 # Shared Utilities
│   │   ├── src/
│   │   └── package.json
│   │
│   ├── 📁 playwright-commands/          # Command Definitions
│   │   ├── src/
│   │   │   ├── indonesian/              # BI Commands
│   │   │   └── english/                 # EN Commands
│   │   └── package.json
│   │
│   └── 📁 qatalyzer-sdk/                 # Official SDK
│       ├── src/
│       └── package.json
│
├── 📁 infrastructure/
│   ├── 📁 docker/                       # Docker Configs
│   │   ├── Dockerfile.web
│   │   ├── Dockerfile.api
│   │   ├── Dockerfile.ai
│   │   └── docker-compose.yml
│   │
│   ├── 📁 k8s/                          # Kubernetes Manifests
│   │   ├── base/
│   │   ├── overlays/
│   │   │   ├── staging/
│   │   │   └── production/
│   │   └── kustomization.yaml
│   │
│   ├── 📁 terraform/                    # Infrastructure as Code
│   │   ├── modules/
│   │   ├── staging/
│   │   └── production/
│   │
│   └── 📁 scripts/                      # Deployment Scripts
│       ├── setup-local.sh
│       ├── deploy-staging.sh
│       └── deploy-production.sh
│
├── 📁 docs/
│   ├── api/                             # API Documentation
│   ├── user-guide/                      # User Guide (BI & EN)
│   ├── developer/                       # Developer Docs
│   └── architecture/                    # Architecture Docs
│
├── 📁 tests/
│   ├── e2e/                             # End-to-end Tests
│   ├── integration/                     # Integration Tests
│   └── unit/                            # Unit Tests
│
├── 📁 scripts/
│   ├── seed-data.js                     # Database Seeding
│   ├── migrate.js                       # Database Migration
│   └── generate-types.js                # Type Generation
│
├── 📁 .github/
│   ├── workflows/
│   │   ├── ci.yml                       # CI Pipeline
│   │   ├── deploy-staging.yml
│   │   └── deploy-production.yml
│   └── PULL_REQUEST_TEMPLATE.md
│
├── 📄 .env.example                      # Environment Template
├── 📄 .gitignore
├── 📄 package.json                      # Root Package (Turborepo)
├── 📄 turbo.json                        # Turborepo Config
├── 📄 docker-compose.yml                # Local Development
└── 📄 README.md
```

---

## Key Files Description

### Root Configuration
| File | Purpose |
|------|---------|
| `package.json` | Workspace root, Turborepo config |
| `turbo.json` | Build pipeline & caching |
| `docker-compose.yml` | Local dev environment |
| `.env.example` | Environment variables template |

### Apps
| Directory | Technology | Purpose |
|-----------|------------|---------|
| `apps/web` | Next.js 14 | Main web dashboard |
| `apps/chrome-extension` | TypeScript, Manifest V3 | Browser recorder |
| `apps/cli` | Node.js | Local test runner CLI |
| `apps/vs-code-extension` | TypeScript | VS Code plugin |

### Services
| Directory | Technology | Purpose |
|-----------|------------|---------|
| `services/api` | Fastify (Node.js) | Main API server |
| `services/ai-services` | Python, FastAPI | AI/ML models |
| `services/runner` | Node.js, Playwright | Test execution |
| `services/collaboration` | Node.js, Socket.io | Real-time collab |

### Packages (Shared Libraries)
| Directory | Purpose |
|-----------|---------|
| `packages/shared-types` | TypeScript interfaces used across apps |
| `packages/shared-utils` | Common utility functions |
| `packages/playwright-commands` | Command definitions & mappings |
| `packages/testease-sdk` | Official JavaScript SDK |

---

## Monorepo Management

This project uses **Turborepo** untuk monorepo management.

### Turborepo Pipeline
```json
{
  "pipeline": {
    "build": {
      "dependsOn": ["^build"],
      "outputs": [".next/**", "dist/**", "build/**"]
    },
    "test": {
      "dependsOn": ["build"]
    },
    "lint": {},
    "dev": {
      "cache": false,
      "persistent": true
    }
  }
}
```

### Development Commands
```bash
# Install all dependencies
npm install

# Start all services in development
npm run dev

# Build all apps and packages
npm run build

# Run tests across all packages
npm run test

# Lint all code
npm run lint
```

---

## Naming Conventions

### Files & Directories
- **Directories**: lowercase-with-hyphens
- **Components**: PascalCase (e.g., `TestEditor.tsx`)
- **Utils**: camelCase (e.g., `parseCommand.ts`)
- **Tests**: `*.test.ts` or `*.spec.ts`

### Code Style
- **TypeScript**: Strict mode enabled
- **ESLint**: Standard config + Prettier
- **Imports**: Absolute imports with `@/` prefix

### Git Branches
- `main` - Production ready
- `staging` - Pre-production
- `feature/*` - Feature branches
- `hotfix/*` - Emergency fixes

---

## Environment Variables

### Required Variables
```bash
# Database
DATABASE_URL=postgresql://user:pass@localhost:5432/testease
# Database
DATABASE_URL=postgresql://qatalyzer:password@localhost:5432/qatalyzer

# AI Services
OPENAI_API_KEY=sk-...
HUGGINGFACE_TOKEN=hf_...

# Storage
S3_BUCKET=testease-artifacts
S3_REGION=us-east-1
AWS_ACCESS_KEY_ID=...
AWS_SECRET_ACCESS_KEY=...

# Auth
JWT_SECRET=your-secret-key
GOOGLE_CLIENT_ID=...
GOOGLE_CLIENT_SECRET=...

# Collaboration
WS_PORT=3001
```

---

*Document Version: 1.2*
*Last Updated: 2026-02-05*
