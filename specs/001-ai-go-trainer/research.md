# Research & Technology Decisions: AI Go Training Platform

**Feature**: AI Go Training Platform
**Date**: 2025-12-19
**Status**: Phase 0 Complete

## Overview

This document captures research findings and technology decisions for building an educational AI Go training platform with multi-platform support (Web + Android).

## Technology Stack Decisions

### Backend API Framework: FastAPI

**Decision**: Use FastAPI 0.104+ for backend services (Game API and Training API)

**Rationale**:
- **Async Support**: Built on Starlette/ASGI, provides native async/await for non-blocking I/O, essential for handling concurrent game requests
- **Automatic OpenAPI**: Generates OpenAPI documentation automatically from code, supporting API-First design principle
- **Type Safety**: Pydantic integration provides request/response validation and serialization with Python type hints
- **Performance**: One of the fastest Python frameworks, suitable for <200ms p95 response time requirement
- **Developer Experience**: Excellent documentation, strong typing reduces bugs

**Alternatives Considered**:
- **Flask**: Mature but lacks native async support, requires extensions for OpenAPI
- **Django REST Framework**: Heavier framework with ORM tied to relational databases; MongoDB integration less native
- **Node.js (Express/Fastify)**: Fast and async-first, but team prefers Python for AI/ML integration

**Best Practices**:
- Use dependency injection for database connections and auth
- Separate routers by domain (games, users, training)
- Use Pydantic models for all request/response schemas
- Implement rate limiting and CORS middleware
- Structure services with repository pattern for data access

---

### AI Framework: PyTorch

**Decision**: Use PyTorch 2.1+ for neural network training and inference

**Rationale**:
- **Research-Friendly**: Pythonic API, dynamic computation graphs make experimentation easier
- **Go AI Precedent**: KataGo (the inspiration) uses PyTorch-like patterns; abundant Go AI research uses PyTorch
- **Educational Focus**: Easier to visualize and understand compared to lower-level frameworks
- **TensorBoard Integration**: Native support for training visualization, aligns with educational goals
- **Community**: Large ecosystem of reinforcement learning libraries (e.g., torch.distributed for future scaling)

**Alternatives Considered**:
- **TensorFlow**: More production-focused, but steeper learning curve and less intuitive for research
- **JAX**: High performance, but smaller ecosystem and less Go AI precedent
- **Custom C++**: Maximum performance but eliminates educational accessibility

**Best Practices**:
- Use `torch.nn.Module` for all models with clear forward pass
- Implement model checkpointing with `torch.save()` for snapshots
- Use DataLoader for efficient self-play game batching
- Enable mixed precision training (FP16) for GPU efficiency
- Separate model definition, training loop, and inference logic
- Use TensorBoard SummaryWriter for logging metrics

**Architecture Pattern** (for educational clarity):
```python
# Convolutional layers for board feature extraction
# Policy head: Outputs move probabilities
# Value head: Outputs position evaluation
```

---

### Database: MongoDB

**Decision**: Use MongoDB 6.0+ for game data, user profiles, and training metadata

**Rationale**:
- **Schema Flexibility**: Game data (SGF variations, move trees) fits naturally in document model
- **JSON-Native**: Direct mapping to API JSON responses, no ORM impedance mismatch
- **Horizontal Scaling**: Future-ready for sharding if user base grows
- **Async Driver**: Motor provides async MongoDB client for FastAPI
- **Query Performance**: Indexes on user_id, game_date, training_game_count support fast queries

**Alternatives Considered**:
- **PostgreSQL**: Excellent for relational data, but game trees and SGF variations awkward in tables; JSONB possible but less native
- **Redis**: Fast but in-memory only; not suitable for persistent game storage at scale
- **File System**: Simple for snapshots, but lacks query capabilities for game library

**Best Practices**:
- Index frequently queried fields: `user_id`, `game_date`, `ai_snapshot_id`
- Use embedded documents for move history (array of moves in game document)
- Separate collections: `users`, `games`, `training_sessions`, `snapshots`
- Use TTL indexes for temporary data (e.g., anonymous game sessions)
- Connection pooling via Motor's async client
- Validate documents with Pydantic before insertion

**Schema Design** (see data-model.md for full details):
- `games`: Embedded move arrays, references to players and snapshots
- `training_sessions`: Metadata about training runs
- `snapshots`: Pointers to file system model files, includes metrics

---

### Web Frontend: React 18+

**Decision**: Use React 18+ with TypeScript for web application

**Rationale**:
- **Component Model**: Perfect for Go board (reusable stone, board, grid components)
- **State Management**: React Query (TanStack Query) for server state, Context for UI state
- **Ecosystem**: Rich library ecosystem (Recharts for visualization, React Router for navigation)
- **Performance**: Virtual DOM and concurrent rendering handle 60fps board updates
- **TypeScript**: Type safety across frontend and API contracts

**Alternatives Considered**:
- **Vue.js**: Simpler learning curve but smaller ecosystem for visualization libraries
- **Svelte**: Excellent performance but less mature ecosystem, team less familiar
- **Canvas/WebGL**: Direct rendering would be faster but loses component abstraction and accessibility

**Best Practices**:
- Use functional components with hooks (no class components)
- React Query for all API calls (caching, invalidation, optimistic updates)
- CSS Modules or Tailwind for styling (avoid CSS-in-JS performance cost)
- Lazy load visualization page (code splitting for Recharts bundle size)
- Memoize expensive calculations (board rendering, score calculation)
- Use React.memo for board grid to prevent unnecessary re-renders

**Key Libraries**:
- **React Router**: Client-side routing
- **TanStack Query**: Server state management and caching
- **Recharts**: Training metrics visualization (line charts, heatmaps)
- **Zustand or Context**: UI state (current move, selected snapshot)
- **Axios or Fetch**: HTTP client

---

### Mobile: React Native 0.72+

**Decision**: Use React Native 0.72+ for Android application

**Rationale**:
- **Code Sharing**: Share business logic, API client, and some UI components with web
- **Development Speed**: Single codebase for Android (iOS future), faster than native Java/Kotlin
- **Performance**: New architecture (Fabric, TurboModules) provides near-native performance
- **Team Efficiency**: JavaScript/React developers can build mobile app
- **Platform Parity**: Easier to maintain feature parity (Constitution Principle III)

**Alternatives Considered**:
- **Native Android (Kotlin)**: Best performance but duplicates effort, team would need Kotlin expertise
- **Flutter**: Cross-platform with good performance, but Dart is new language, less code sharing with React web
- **Ionic/Capacitor**: Web-based hybrid, slower performance for 60fps board rendering

**Best Practices**:
- Use React Navigation for native-feeling navigation
- Optimize FlatList for game history scrolling
- Use react-native-svg for board rendering (scalable across device sizes)
- Implement touch gestures with react-native-gesture-handler
- Cache network responses aggressively for offline replay
- Test on multiple Android versions and screen sizes

**Key Libraries**:
- **React Navigation**: Native navigation patterns
- **React Native SVG**: Scalable board rendering
- **React Native Charts**: Visualization (alternative to Recharts)
- **AsyncStorage**: Local persistence for saved games
- **React Native Gesture Handler**: Touch interactions

---

### Architecture Pattern: Microservices

**Decision**: Separate services for Training, Game API, Web, Mobile

**Rationale** (see Complexity Tracking in plan.md):
- **Independent Scaling**: Training needs GPU, Game API needs horizontal CPU scaling
- **Technology Isolation**: PyTorch training vs FastAPI serving have different runtime needs
- **Fault Tolerance**: Training crashes don't affect gameplay
- **Development Parallelism**: Teams work independently on services

**Service Communication**:
- **Game API ↔ Training Service**: REST API (POST /inference for AI moves, GET /snapshots)
- **Web/Mobile ↔ Game API**: REST API with JWT authentication
- **Training Service ↔ Storage**: Direct file system access for model files, MongoDB for metadata

**Deployment Strategy**:
- Docker containers for each service
- docker-compose for local development
- Future: Kubernetes for production (out of initial scope)

**Best Practices**:
- Define clear service boundaries (no shared databases between services)
- Use API versioning (/v1/games) from the start
- Implement health check endpoints (/health)
- Centralized logging (structured JSON logs)
- Circuit breaker pattern for service-to-service calls

---

## Go-Specific Research

### Go Game Rules Implementation

**Libraries Considered**:
- **python-sgf**: Python library for SGF parsing
- **gomill**: Python Go toolkit (rules engine, SGF support)
- **Custom implementation**: Roll our own rules engine

**Decision**: Start with custom lightweight rules engine, use python-sgf for SGF parsing

**Rationale**:
- Educational goal: Understanding Go rules is part of the value
- Existing libraries may be overkill (we don't need full GTP protocol)
- Custom rules engine can be optimized for our UI needs
- python-sgf handles complex SGF parsing (variations, comments)

**Rules to Implement**:
1. Stone placement and alternating turns
2. Capture detection (flood fill for groups, liberty counting)
3. Ko rule (simple ko) and Superko (positional superko)
4. Scoring (area scoring Chinese rules, optionally territory scoring Japanese rules)

---

### Neural Network Architecture for Go

**Research Findings** (based on AlphaGo Zero, KataGo):

**Proven Architecture**:
```
Input: 19x19 board with feature planes (current stones, previous positions, color to play)
↓
Convolutional Blocks (10-20 residual blocks)
  - Conv2D → BatchNorm → ReLU → Conv2D → BatchNorm → Skip Connection
↓
Split into two heads:
  1. Policy Head: Conv → Flatten → Linear → Softmax (19x19 + pass = 362 outputs)
  2. Value Head: Conv → Flatten → Linear → Tanh (single output: position value)
```

**Training Approach**:
- **Self-Play**: AI plays against itself starting from random play
- **MCTS** (Monte Carlo Tree Search): Optional for stronger play, initially use raw policy
- **Loss Function**: Policy loss (cross-entropy) + Value loss (MSE) + L2 regularization
- **Optimizer**: Adam or SGD with momentum, learning rate schedule

**Snapshot Timing**:
- Capture every 5,000 games (configurable)
- Store: model weights (.pth), game count, metrics (win rate, loss), timestamp

---

## Performance Optimization Research

### AI Inference Speed

**Target**: <10 seconds per move on mid-range GPU

**Optimizations**:
- Batch inference: Process multiple positions in parallel (self-play games)
- Model quantization: Reduce FP32 to FP16 for inference (TorchScript or ONNX)
- Smaller initial model: 10 residual blocks for MVP, scale up later
- CPU fallback: Support inference without GPU (slower but accessible)

### Frontend Performance

**Target**: 60fps board rendering, <100ms UI response

**Optimizations**:
- Canvas rendering for board instead of SVG (fewer DOM nodes)
- Virtualized lists for game history (react-window)
- Debounce move input to avoid rapid re-renders
- Web Workers for SGF parsing and game analysis (off main thread)
- Lazy load training visualization page (reduces initial bundle)

### Database Query Performance

**Target**: <50ms for game queries, <200ms for complex aggregations

**Optimizations**:
- Compound indexes: `{user_id: 1, game_date: -1}`
- Limit result sets (pagination with skip/limit)
- Project only needed fields (exclude large move arrays when listing games)
- Aggregate pipeline for training statistics

---

## Security Considerations

### Authentication & Authorization

**Approach**: JWT tokens with refresh token pattern

**Implementation**:
- **Registration/Login**: POST /auth/register, POST /auth/login → returns access + refresh tokens
- **Access Token**: Short-lived (15 min), includes user_id claim
- **Refresh Token**: Long-lived (7 days), stored in httpOnly cookie (web) or secure storage (mobile)
- **Token Refresh**: POST /auth/refresh → returns new access token
- **Logout**: POST /auth/logout → invalidates refresh token

**Authorization Rules**:
- Users can only read/write their own games
- Training snapshots are publicly readable (educational)
- Admin role for future management features (out of scope for MVP)

### Input Validation

- Pydantic models validate all API inputs
- Board coordinates: 0-18 range for 19x19 board
- SGF file size limit: 10MB
- Rate limiting: 100 requests/minute per user

### Data Protection

- Passwords hashed with bcrypt (cost factor 12)
- HTTPS/TLS required in production
- MongoDB connection string in environment variables (never committed)
- Secrets managed via environment variables or secret manager

---

## Development Workflow

### Local Setup

**Prerequisites**:
- Python 3.11+, Node.js 18+
- Docker & Docker Compose
- CUDA-capable GPU (optional, for training)

**Quick Start**:
```bash
# Clone repo and install dependencies
git clone <repo> && cd go-wizard
docker-compose up -d mongodb  # Start MongoDB
cd services/game-api && pip install -r requirements.txt
cd services/training && pip install -r requirements.txt
cd web && npm install
cd mobile && npm install

# Run services
# Terminal 1: Game API
cd services/game-api && uvicorn src.main:app --reload

# Terminal 2: Training Service (if training)
cd services/training && python -m src.training.train

# Terminal 3: Web Frontend
cd web && npm run dev

# Terminal 4: Mobile (Android emulator or device connected)
cd mobile && npm run android
```

### Testing Strategy

**Unit Tests**:
- Backend: pytest with fixtures for database mocking
- Frontend: Jest + React Testing Library
- Coverage target: 80% for critical paths

**Integration Tests**:
- API contract tests: Test OpenAPI spec compliance
- Service-to-service: Mock Training Service responses in Game API tests

**E2E Tests**:
- Web: Playwright (user flows: play game, upload SGF, view training)
- Mobile: Detox (same user flows on Android)

### CI/CD Pipeline (Future)

- **Build**: Docker images for each service
- **Test**: Run all unit, integration, E2E tests
- **Deploy**: Push to container registry, deploy to staging
- **Smoke Tests**: Basic health checks post-deployment

---

## Open Questions & Future Research

### Deferred to Implementation Phase

1. **Distributed Training**: How to scale training across multiple GPUs/machines?
   - *Decision*: Single GPU MVP, revisit if training is bottleneck

2. **Game Analysis Features**: Should we add move suggestions beyond simple hints?
   - *Decision*: Out of scope for MVP, focus on visualization

3. **MCTS Integration**: Should initial AI use MCTS or raw policy?
   - *Decision*: Start with raw policy network for simplicity, add MCTS in v2 if needed

4. **Cloud Storage for Snapshots**: Should models be in S3/GCS instead of local file system?
   - *Decision*: Local file system for MVP, migrate to cloud storage when snapshots exceed disk capacity

5. **Real-time Training Progress**: Should web UI stream training metrics in real-time?
   - *Decision*: Polling API every 30 seconds sufficient for MVP, WebSocket in v2 if requested

---

## Summary

**Stack Finalized**:
- **Backend**: FastAPI (Game API + Training API), PyTorch (AI)
- **Storage**: MongoDB (data), File system (model snapshots)
- **Frontend**: React 18 (web), React Native (Android)
- **Architecture**: Microservices (4 services)

**Key Risks Identified**:
1. **Training Time**: Reaching playable AI strength may take days/weeks → Mitigation: Start with smaller board (9x9) for faster iteration
2. **Model Size**: Snapshots may consume significant disk space → Mitigation: Compress models, implement retention policy
3. **Mobile Performance**: Rendering training visualizations on mobile may be slow → Mitigation: Simplify heatmaps, use native charts library

**Next Steps**: Proceed to Phase 1 (data-model.md, contracts/, quickstart.md)
