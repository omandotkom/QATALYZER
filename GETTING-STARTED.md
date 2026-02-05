# Getting Started
## QATALYZER - Quick Start Guide

---

## Prerequisites

- **Node.js**: v20+ 
- **Python**: v3.11+
- **Docker** & **Docker Compose**
- **Git**
- **Chrome Browser** (untuk extension development)

---

## Step-by-Step Setup

### 1. Clone Repository

```bash
git clone https://github.com/your-org/qatalyzer.git
cd qatalyzer
```

### 2. Install Dependencies

```bash
# Install Node.js dependencies
npm install

# Install Python dependencies untuk AI services
cd services/ai-services
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cd ../..
```

### 3. Setup Environment Variables

```bash
cp .env.example .env
# Edit .env dengan konfigurasi lokal Anda
```

### 4. Start Infrastructure Services

```bash
# Start PostgreSQL (single database)
docker-compose up -d postgres
```

### 5. Run Database Migrations

```bash
cd services/api
npx prisma migrate dev
cd ../..
```

### 6. Start Development Servers

```bash
# Start all services (gunakan tab terminal terpisah)

# Terminal 1: API Server
cd services/api
npm run dev

# Terminal 2: AI Services
cd services/ai-services
python -m uvicorn src.api.main:app --reload --port 5000

# Terminal 3: Web Dashboard
cd apps/web
npm run dev

# Terminal 4: Chrome Extension (build mode)
cd apps/chrome-extension
npm run build:watch
```

Atau gunakan Turborepo untuk start semua sekaligus:
```bash
npm run dev
```

### 7. Load Chrome Extension (Development)

1. Buka Chrome: `chrome://extensions/`
2. Enable "Developer mode"
3. Click "Load unpacked"
4. Pilih folder: `apps/chrome-extension/build`

---

## Project Structure Overview

```
QATALYZER/
├── apps/           # Aplikasi end-user
│   ├── web/        # Dashboard web (Next.js)
│   ├── chrome-extension/
│   └── cli/
├── services/       # Backend services
│   ├── api/        # Main API (Fastify)
│   ├── ai-services/# AI/ML (Python)
│   ├── runner/     # Test runner
│   └── collaboration/
├── packages/       # Shared libraries
└── infrastructure/ # Docker, K8s, Terraform
```

---

## Development Workflow

### Menambahkan Feature Baru

1. **Buat branch baru**
   ```bash
   git checkout -b feature/nama-feature
   ```

2. **Develop dengan TDD**
   ```bash
   # Tulis test dulu
   npm run test:watch
   
   # Implementasi
   # ...
   
   # Pastikan test pass
   npm run test
   ```

3. **Lint & Type Check**
   ```bash
   npm run lint
   npm run type-check
   ```

4. **Commit & Push**
   ```bash
   git add .
   git commit -m "feat: deskripsi feature"
   git push origin feature/nama-feature
   ```

5. **Buat Pull Request**
   - PR ke `staging` branch
   - Pastikan CI pass
   - Request review

---

## Testing

### Run All Tests
```bash
npm run test
```

### Run Specific Test
```bash
# Unit tests only
npm run test:unit

# Integration tests
npm run test:integration

# E2E tests
npm run test:e2e
```

### Test Coverage
```bash
npm run test:coverage
```

---

## Debugging

### VS Code Launch Configurations

Tambahkan ke `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug API",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npm",
      "runtimeArgs": ["run", "dev"],
      "cwd": "${workspaceFolder}/services/api"
    },
    {
      "name": "Debug AI Services",
      "type": "python",
      "request": "launch",
      "module": "uvicorn",
      "args": ["src.api.main:app", "--reload", "--port", "5000"],
      "cwd": "${workspaceFolder}/services/ai-services"
    }
  ]
}
```

---

## Common Issues

### Issue: PostgreSQL connection refused
```bash
# Pastikan Docker container running
docker-compose ps

# Restart database
docker-compose restart postgres
```

### Issue: Python module not found
```bash
cd services/ai-services
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Issue: Chrome extension tidak load
- Pastikan build berhasil: `npm run build` di folder extension
- Check manifest.json valid
- Reload extension di chrome://extensions/

---

## Useful Commands

| Command | Description |
|---------|-------------|
| `npm run build` | Build semua packages & apps |
| `npm run lint` | Lint semua code |
| `npm run lint:fix` | Auto-fix lint issues |
| `npm run type-check` | TypeScript type checking |
| `npm run clean` | Bersihkan build artifacts |
| `docker-compose logs -f` | Lihat semua service logs |
| `docker-compose down -v` | Hapus semua containers & volumes |

---

## Resources

- [Product Requirements](./docs/01-PRODUCT-REQUIREMENTS.md)
- [Technical Architecture](./architecture/01-TECHNICAL-ARCHITECTURE.md)
- [Implementation Roadmap](./roadmap/01-IMPLEMENTATION-ROADMAP.md)
- [API Documentation](./docs/api/README.md)

---

## Contributing

1. Baca [CONTRIBUTING.md](./CONTRIBUTING.md)
2. Ikuti [Code of Conduct](./CODE_OF_CONDUCT.md)
3. Buat issue untuk diskusi sebelum major changes

---

## Support

- 💬 Discord: [https://discord.gg/qatalyzer](https://discord.gg/qatalyzer)
- 📧 Email: support@qatalyzer.ai
- 📖 Docs: [https://docs.qatalyzer.ai](https://docs.qatalyzer.ai)

---

*Selamat menganalisis! 🚀*
