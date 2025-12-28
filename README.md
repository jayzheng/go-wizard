# GoWizard - AI Go Training Platform

An educational AI Go training platform that records and visualizes neural network evolution during self-play training. Play Go games, study professional games from SGF files, and observe AI learning progression through weight visualizations.

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- Docker & Docker Compose
- (Optional) NVIDIA GPU with CUDA 11.8+ for AI training

### Setup

```bash
# 1. Clone and navigate to repository
cd go-wizard

# 2. Start MongoDB
docker-compose up -d mongodb

# 3. Set up Game API
cd services/game-api
cp .env.example .env
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cd ../..

# 4. Set up Training Service
cd services/training
cp .env.example .env
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cd ../..

# 5. Set up Web Frontend (when ready)
cd web
cp .env.example .env
npm install
cd ..

# 6. Set up Mobile App (when ready)
cd mobile
cp .env.example .env
npm install
cd ..
```

### Run Services

```bash
# Terminal 1: Game API
cd services/game-api
source venv/bin/activate
uvicorn src.main:app --reload --port 8000

# Terminal 2: Training Service
cd services/training
source venv/bin/activate
uvicorn src.main:app --reload --port 8001

# Terminal 3: Web Frontend (when implemented)
cd web
npm run dev

# Terminal 4: Mobile App (when implemented)
cd mobile
npm run android
```

### Verify Installation

```bash
# Health checks
curl http://localhost:8000/api/v1/health  # Game API
curl http://localhost:8001/api/v1/health  # Training Service

# Test user registration
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "username": "testuser",
    "password": "TestPass123!"
  }'
```

## 📁 Project Structure

```
go-wizard/
├── services/
│   ├── game-api/           # FastAPI backend for games, users, SGF
│   │   ├── src/
│   │   │   ├── api/        # API endpoints (auth ✅)
│   │   │   ├── models/     # Pydantic models (User ✅)
│   │   │   ├── auth/       # Authentication (JWT ✅, security ✅)
│   │   │   ├── db/         # Database connection ✅
│   │   │   ├── middleware/ # Middleware (auth ✅)
│   │   │   ├── services/   # Business logic (TO-DO)
│   │   │   └── main.py     # FastAPI app ✅
│   │   └── tests/          # Unit, integration, contract tests
│   │
│   └── training/           # PyTorch AI training service
│       ├── src/
│       │   ├── models/     # Neural network architectures (TO-DO)
│       │   ├── training/   # Self-play training loop (TO-DO)
│       │   ├── inference/  # AI move generation (TO-DO)
│       │   ├── db/         # Database connection ✅
│       │   └── main.py     # FastAPI app ✅
│       └── tests/
│
├── web/                    # React web frontend (TO-DO)
│   ├── src/
│   │   ├── components/     # UI components
│   │   ├── pages/          # Pages
│   │   └── services/       # API clients
│   └── tests/
│
├── mobile/                 # React Native Android app (TO-DO)
│   ├── src/
│   │   ├── components/
│   │   ├── screens/
│   │   └── services/
│   └── tests/
│
├── shared/                 # Shared libraries
├── docker-compose.yml      # ✅ Docker orchestration
├── .gitignore              # ✅ Git ignore patterns
└── .dockerignore           # ✅ Docker ignore patterns
```

## ✅ Implementation Status

### Phase 1: Setup (T001-T010) - ✅ COMPLETE
- ✅ T001: Project structure created
- ✅ T002-T005: Python/Node.js projects initialized
- ✅ T006: docker-compose.yml configured
- ✅ T007-T008: MongoDB connections
- ✅ T009: Linting configured (Black, Pylint, ESLint, Prettier)
- ✅ T010: .env.example files

### Phase 2: Foundational (T011-T028) - ⏳ IN PROGRESS
#### Completed:
- ✅ T011: User model schema
- ✅ T012: Password hashing (bcrypt)
- ✅ T013: JWT token generation/validation
- ✅ T014: User registration endpoint
- ✅ T015: User login endpoint
- ✅ T016: Token refresh endpoint
- ✅ T017: Authentication middleware
- ✅ T023-T024: FastAPI apps (Game API + Training Service)
- ✅ T027-T028: Health check endpoints

#### Remaining:
- ⏸️  T018: Unit tests for auth module
- ⏸️  T019: MongoDB indexes for users
- ⏸️  T020-T021: Repository pattern implementation
- ⏸️  T022: Database migration script
- ⏸️  T025-T026: Error handling and logging middleware

### Phase 3-9: User Stories (T029-T200) - 📋 PENDING
All user story implementations are ready to begin after Phase 2 completes.

## 🎯 Next Steps

### Immediate Actions:

1. **Complete Phase 2 Foundational Tasks**
   - Implement remaining foundational tasks (T018-T026)
   - See [specs/001-ai-go-trainer/tasks.md](specs/001-ai-go-trainer/tasks.md) for details

2. **Start User Story 1: Interactive Go Board (MVP)**
   - Write tests first (T029-T034) ✅ TDD required
   - Implement Go rules engine (T037)
   - Create Game/Move models (T035-T036)
   - Build React board component (T047-T056)

3. **Test and Iterate**
   - Verify health endpoints
   - Test authentication flow
   - Create a test game via API

### How to Continue Implementation:

Refer to [specs/001-ai-go-trainer/tasks.md](specs/001-ai-go-trainer/tasks.md) for the complete task list (200 tasks organized by phase and user story).

**Key Implementation Pattern:**
1. **Write tests FIRST** (TDD approach per constitution)
2. **Get stakeholder approval** on test scenarios
3. **Implement to make tests pass**
4. **Refactor** while keeping tests green

## 📚 Documentation

- [Feature Specification](specs/001-ai-go-trainer/spec.md)
- [Implementation Plan](specs/001-ai-go-trainer/plan.md)
- [Data Model](specs/001-ai-go-trainer/data-model.md)
- [API Contracts](specs/001-ai-go-trainer/contracts/)
- [Tasks Breakdown](specs/001-ai-go-trainer/tasks.md)
- [Quick Start Guide](specs/001-ai-go-trainer/quickstart.md)
- [Research & Tech Decisions](specs/001-ai-go-trainer/research.md)

## 🧪 Testing

```bash
# Backend tests
cd services/game-api
pytest tests/

cd services/training
pytest tests/

# Frontend tests (when implemented)
cd web
npm test

cd mobile
npm test
```

## 🐛 Troubleshooting

See [quickstart.md](specs/001-ai-go-trainer/quickstart.md) for common issues and solutions.

## 📖 API Documentation

- **Game API**: http://localhost:8000/docs (Swagger UI)
- **Training API**: http://localhost:8001/docs (Swagger UI)

## 🤝 Contributing

Follow TDD approach (Constitution Principle IV - NON-NEGOTIABLE):
1. Write failing tests
2. Get approval on test scenarios
3. Implement minimal code to pass
4. Refactor

See [.specify/memory/constitution.md](.specify/memory/constitution.md) for all development principles.

## 📄 License

[Your License Here]

---

**🎮 Ready to build an educational AI Go platform!**

Start by completing Phase 2 foundational tasks, then implement User Story 1 for the MVP.
