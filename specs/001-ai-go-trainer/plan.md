# Implementation Plan: AI Go Training Platform

**Branch**: `001-ai-go-trainer` | **Date**: 2025-12-19 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-ai-go-trainer/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary
#a Test

Build an educational AI Go training platform that records and visualizes neural network evolution during self-play training. The system enables users to play Go games (human vs human, human vs AI), replay games from SGF files, and observe AI learning progression through weight visualizations. Platform includes web (ReactJS) and Android (React Native) interfaces with feature parity, backed by microservices architecture using FastAPI and PyTorch for AI training.

## Technical Context

**Language/Version**: Python 3.11+ (backend/AI), JavaScript/TypeScript ES2022+ (frontend), Java 11+ (Android)
**Primary Dependencies**:
  - Backend: FastAPI 0.104+, PyTorch 2.1+, Motor (async MongoDB driver)
  - Frontend: React 18+, TanStack Query, React Router, Recharts (visualization)
  - Mobile: React Native 0.72+, React Navigation, React Native Charts
  - AI: PyTorch, NumPy, tensorboard for visualization
**Storage**: MongoDB 6.0+ for game data, user profiles, training metadata; File system for model checkpoints (compressed .pth files)
**Testing**:
  - Backend: pytest, pytest-asyncio, httpx for API testing
  - Frontend: Jest, React Testing Library, Playwright for E2E
  - Mobile: Jest, React Native Testing Library, Detox for E2E
  - AI: pytest for training pipeline, model validation tests
**Target Platform**:
  - Backend: Linux/macOS server (Docker containers)
  - Web: Modern browsers (Chrome 90+, Firefox 88+, Safari 14+)
  - Mobile: Android 8.0+ (API level 26+)
  - AI Training: GPU-enabled machine (NVIDIA CUDA 11.8+ recommended, CPU fallback supported)
**Project Type**: Microservices (Web + Mobile + API + AI Training Service)
**Performance Goals**:
  - AI move generation: <10 seconds on mid-range GPU, <30 seconds on CPU
  - API response time: <200ms p95 for game moves, <500ms for SGF parsing
  - Frontend: <100ms UI response to user input, 60fps board rendering
  - Training: 1000+ self-play games per day on single GPU
**Constraints**:
  - Model snapshots: <500MB compressed per snapshot
  - Training snapshot capture: <5 seconds interruption
  - Concurrent users: 100+ simultaneous games without degradation
  - Mobile data: Visualization data must be optimized for mobile networks
**Scale/Scope**:
  - Initial: Single-user or small team (10-50 users)
  - Snapshots: 20-50 snapshots over 100k training games
  - Games stored: 10k+ games per user
  - Board size: 19x19 primary, 9x9 and 13x13 supported

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### I. Component Modularity ✅ PASS
- **Status**: COMPLIANT
- **Evidence**: Microservices architecture separates concerns into distinct services:
  - Training Service: Isolated AI training with snapshot management
  - Game API Service: Game logic, user management, data persistence
  - Web Frontend: UI components, state management
  - Mobile App: Platform-specific UI with shared business logic via API
- Each service is independently testable and deployable

### II. API-First Design ✅ PASS
- **Status**: COMPLIANT
- **Evidence**:
  - OpenAPI/Swagger contracts will be defined before frontend implementation
  - Game API provides REST endpoints consumed by both web and mobile
  - Training Service exposes API for snapshot management and AI inference
  - Contract-driven development ensures web and mobile develop against stable API
- **Artifacts**: contracts/ directory will contain OpenAPI specifications

### III. Multi-Platform Parity ✅ PASS
- **Status**: COMPLIANT
- **Evidence**:
  - All 6 user stories (P1-P6) explicitly include web and Android implementations
  - Shared backend API ensures consistent game logic and data
  - User Story 6 (Priority P6) specifically addresses Android parity
  - Cross-platform data sync via API authentication

### IV. Test-First Development (NON-NEGOTIABLE) ✅ PASS
- **Status**: COMPLIANT - Will be enforced during implementation
- **Evidence**:
  - Each user story includes acceptance scenarios that become test cases
  - Tasks will require writing tests before implementation
  - pytest for backend, Jest for frontend, training pipeline tests for AI
- **Enforcement**: Tasks.md will structure work as: Write Tests → Approve → Implement → Refactor

### V. Integration Testing ✅ PASS
- **Status**: COMPLIANT
- **Evidence**: Critical integration points identified:
  - Web/Mobile ↔ Game API: Game moves, SGF upload, game recording
  - Game API ↔ Training Service: AI opponent requests, snapshot retrieval
  - Training Service ↔ Storage: Snapshot persistence, model loading
  - Cross-platform: Web and Android sync via API
- **Tests Required**: Contract tests for all API endpoints, E2E tests for user journeys

### VI. Code Review Required ✅ PASS
- **Status**: COMPLIANT - Process requirement
- **Evidence**: Development workflow will enforce code review before merge
- **Note**: This is a process requirement enforced during implementation phase

### VII. Observability Required ✅ PASS
- **Status**: COMPLIANT
- **Evidence**:
  - FastAPI includes built-in logging and request tracking
  - Training Service will log training progress, snapshot captures, errors
  - MongoDB operations will be logged with query performance
  - Frontend will log user actions and errors to backend
  - TensorBoard integration for AI training visualization

### VIII. Simplicity/YAGNI ⚠️ ATTENTION REQUIRED
- **Status**: COMPLIANT WITH JUSTIFICATION
- **Evidence**: Microservices architecture adds complexity
- **Justification Required**: See Complexity Tracking section below
- **Mitigation**: Start with monolithic deployment, split services only when scaling needs arise

### IX. Security Standards ✅ PASS
- **Status**: COMPLIANT
- **Evidence**:
  - Authentication: JWT tokens for web/mobile API access
  - Authorization: User can only access their own saved games
  - Input validation: FastAPI Pydantic models validate all inputs
  - Data encryption: HTTPS/TLS for all API communication
  - Password hashing: bcrypt for user credentials
  - MongoDB injection prevention: Motor driver with parameterized queries
  - CORS configured for web frontend

### Summary
**Overall Status**: ✅ PASS with attention to Simplicity principle
**Violations Requiring Justification**: 1 (Microservices architecture complexity)
**Action Required**: Justify microservices architecture in Complexity Tracking section

## Project Structure

### Documentation (this feature)

```text
specs/001-ai-go-trainer/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
│   ├── game-api.yaml    # Game API OpenAPI spec
│   └── training-api.yaml # Training Service OpenAPI spec
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)

```text
# Microservices Architecture

services/
├── training/                    # AI Training Service (PyTorch)
│   ├── src/
│   │   ├── models/             # Neural network architectures
│   │   ├── training/           # Self-play training loop
│   │   ├── inference/          # AI move generation
│   │   ├── snapshots/          # Snapshot capture and management
│   │   └── api/                # FastAPI endpoints for training service
│   ├── tests/
│   │   ├── unit/
│   │   ├── integration/
│   │   └── fixtures/
│   ├── Dockerfile
│   └── requirements.txt
│
├── game-api/                   # Game API Service (FastAPI)
│   ├── src/
│   │   ├── models/            # Pydantic models, MongoDB schemas
│   │   ├── services/          # Business logic (game rules, SGF parsing)
│   │   ├── api/               # FastAPI routers (games, users, sgf)
│   │   ├── auth/              # JWT authentication
│   │   └── db/                # MongoDB connection, repositories
│   ├── tests/
│   │   ├── contract/          # API contract tests
│   │   ├── integration/       # Service integration tests
│   │   └── unit/
│   ├── Dockerfile
│   └── requirements.txt
│
web/                            # ReactJS Web Frontend
├── src/
│   ├── components/
│   │   ├── board/             # Go board rendering
│   │   ├── game/              # Game controls, move history
│   │   ├── visualization/     # Training visualization charts
│   │   └── common/            # Shared UI components
│   ├── pages/
│   │   ├── PlayPage.tsx       # Game playing interface
│   │   ├── HistoryPage.tsx    # Saved games library
│   │   ├── TrainingPage.tsx   # AI training visualization
│   │   └── SGFViewerPage.tsx  # SGF file replay
│   ├── services/
│   │   ├── api/               # API client (fetch wrappers)
│   │   ├── game/              # Game state management
│   │   └── sgf/               # SGF parser
│   ├── hooks/                  # React custom hooks
│   └── utils/                  # Helper functions
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/                    # Playwright tests
├── Dockerfile
└── package.json

mobile/                         # React Native Android App
├── src/
│   ├── components/
│   │   ├── board/             # Go board for mobile
│   │   ├── game/              # Game controls (touch-optimized)
│   │   ├── visualization/     # Training viz (mobile-optimized)
│   │   └── common/
│   ├── screens/               # Mobile screens (similar to web pages)
│   ├── services/              # Shared with web (API client)
│   ├── navigation/            # React Navigation setup
│   └── utils/
├── android/                    # Android native code
├── tests/
│   └── e2e/                    # Detox tests
└── package.json

shared/                         # Shared libraries (optional)
├── go-rules/                   # Go game rules (if shared between services)
└── types/                      # TypeScript types for API contracts

docker-compose.yml              # Local development orchestration
```

**Structure Decision**:

Microservices architecture selected to address the following requirements:

1. **Independent Scaling**: AI training service is compute-intensive (GPU) and scales differently from game API (CPU-bound, stateless). Training can run on GPU-enabled machines while game API runs on standard servers.

2. **Technology Separation**: AI training requires Python/PyTorch ecosystem, while game API benefits from FastAPI's async capabilities. Web/mobile are naturally separate frontend services.

3. **Development Parallelism**: Teams can work independently on:
   - AI researchers: Training service (PyTorch models, self-play)
   - Backend developers: Game API (game logic, SGF, persistence)
   - Frontend developers: Web app (React)
   - Mobile developers: Android app (React Native)

4. **Deployment Flexibility**: Training service can be deployed only when active training is needed, saving infrastructure costs. Game API and frontends run continuously.

5. **Fault Isolation**: If training crashes during long training runs, game playing features remain operational.

**Trade-offs Accepted**:
- Added complexity: Multiple services to deploy and monitor
- Network latency: Inter-service communication adds overhead
- Development overhead: More boilerplate, Docker containers, service discovery

**Justification** (see Complexity Tracking): The independent scaling needs and technology requirements justify the added complexity. Without separation, a single service would need to handle both GPU-intensive AI training and high-throughput game API requests, leading to resource contention and deployment challenges.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| **Microservices Architecture** (Simplicity/YAGNI) | AI training requires GPU-enabled machines with PyTorch/CUDA, while game API is CPU-bound stateless service. Training runs are long-lived (hours/days) while game API serves quick requests (<200ms). Deployment needs are fundamentally different. | **Monolithic app**: Single app handling both training and game logic would cause resource contention. GPU machine would be over-provisioned for game API, or game API would lack GPU for training. Training crashes would take down game playing. Cannot scale components independently. |
| **4 separate deployable services** (Training, Game API, Web, Mobile) | Each serves distinct purpose: Training = GPU compute, Game API = stateless requests, Web = browser client, Mobile = native app. Web and Mobile naturally separate. Training and Game API have different scaling/deployment needs. | **3 services** (combine Training + Game API): Would force game API to run on expensive GPU machines even when training is idle. Training process would share resources with user-facing game API, causing performance degradation. **2 services** (monolithic backend): Eliminates ability to scale AI training independently, requires all servers to have GPUs. |
