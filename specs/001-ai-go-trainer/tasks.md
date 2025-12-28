# Tasks: AI Go Training Platform

**Input**: Design documents from `/specs/001-ai-go-trainer/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/

**Tests**: Following constitution principle IV (Test-First Development - NON-NEGOTIABLE), ALL user stories include test tasks written BEFORE implementation.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

Microservices architecture:
- **Training Service**: `services/training/src/`
- **Game API**: `services/game-api/src/`
- **Web Frontend**: `web/src/`
- **Mobile App**: `mobile/src/`
- **Shared**: `shared/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project root structure with services/, web/, mobile/, shared/ directories
- [ ] T002 Initialize Python project for Game API in services/game-api/ with FastAPI, Motor, Pydantic
- [ ] T003 [P] Initialize Python project for Training Service in services/training/ with PyTorch, FastAPI
- [ ] T004 [P] Initialize React project in web/ with TypeScript, TanStack Query, React Router
- [ ] T005 [P] Initialize React Native project in mobile/ with TypeScript, React Navigation
- [ ] T006 [P] Create docker-compose.yml with MongoDB, Game API, Training Service configurations
- [ ] T007 [P] Configure MongoDB connection in services/game-api/src/db/connection.py
- [ ] T008 [P] Configure MongoDB connection in services/training/src/db/connection.py
- [ ] T009 [P] Set up linting (pylint/black for Python, ESLint/Prettier for JS/TS)
- [ ] T010 [P] Create .env.example files for all services with required environment variables

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Authentication & User Management

- [ ] T011 Create User model schema in services/game-api/src/models/user.py (MongoDB document)
- [ ] T012 [P] Implement password hashing utilities in services/game-api/src/auth/security.py using bcrypt
- [ ] T013 Implement JWT token generation and validation in services/game-api/src/auth/jwt.py
- [ ] T014 Implement user registration endpoint POST /auth/register in services/game-api/src/api/auth.py
- [ ] T015 Implement user login endpoint POST /auth/login in services/game-api/src/api/auth.py
- [ ] T016 [P] Implement token refresh endpoint POST /auth/refresh in services/game-api/src/api/auth.py
- [ ] T017 Create authentication middleware for protected routes in services/game-api/src/middleware/auth.py
- [ ] T018 Write unit tests for auth module in services/game-api/tests/unit/test_auth.py

### Database Infrastructure

- [ ] T019 [P] Create MongoDB indexes for users collection in services/game-api/src/db/indexes.py
- [ ] T020 [P] Create base repository pattern in services/game-api/src/repositories/base_repository.py
- [ ] T021 [P] Implement UserRepository in services/game-api/src/repositories/user_repository.py
- [ ] T022 [P] Create database migration script for initial collections in services/game-api/scripts/init_db.py

### API Infrastructure

- [ ] T023 [P] Set up FastAPI app with CORS middleware in services/game-api/src/main.py
- [ ] T024 [P] Set up FastAPI app in services/training/src/main.py
- [ ] T025 [P] Implement error handling middleware in services/game-api/src/middleware/error_handler.py
- [ ] T026 [P] Implement logging configuration in services/game-api/src/utils/logging.py
- [ ] T027 [P] Create health check endpoint GET /health in services/game-api/src/api/health.py
- [ ] T028 [P] Create health check endpoint GET /health in services/training/src/api/health.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Interactive Go Game Board (Priority: P1) 🎯 MVP

**Goal**: Deliver a playable Go game interface with correct rules enforcement

**Independent Test**: Place stones on the board, capture opponent stones, validate legal moves. Complete a game and request scoring.

### Tests for User Story 1 (TDD - WRITE FIRST) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T029 [P] [US1] Write contract test for POST /games endpoint in services/game-api/tests/contract/test_games_api.py
- [ ] T030 [P] [US1] Write contract test for POST /games/{game_id}/moves in services/game-api/tests/contract/test_games_api.py
- [ ] T031 [P] [US1] Write contract test for POST /games/{game_id}/score in services/game-api/tests/contract/test_games_api.py
- [ ] T032 [P] [US1] Write unit tests for Go rules engine in services/game-api/tests/unit/test_go_rules.py (stone placement, capture, ko, superko)
- [ ] T033 [P] [US1] Write integration test for full game flow in services/game-api/tests/integration/test_game_flow.py
- [ ] T034 [P] [US1] Write E2E test for web board UI in web/tests/e2e/game-board.spec.ts (place stone, capture, scoring)

### Backend Implementation for User Story 1

- [ ] T035 [P] [US1] Create Game model schema in services/game-api/src/models/game.py
- [ ] T036 [P] [US1] Create Move model schema in services/game-api/src/models/move.py
- [ ] T037 [US1] Implement Go rules engine in services/game-api/src/services/go_rules.py (depends on T035, T036)
- [ ] T038 [US1] Implement GameRepository in services/game-api/src/repositories/game_repository.py (depends on T035)
- [ ] T039 [US1] Implement GameService for game creation in services/game-api/src/services/game_service.py (depends on T037, T038)
- [ ] T040 [US1] Implement GameService.make_move() for move validation and capture in services/game-api/src/services/game_service.py
- [ ] T041 [US1] Implement territory scoring algorithm in services/game-api/src/services/scoring_service.py
- [ ] T042 [US1] Create POST /games endpoint in services/game-api/src/api/games.py
- [ ] T043 [US1] Create GET /games/{game_id} endpoint in services/game-api/src/api/games.py
- [ ] T044 [US1] Create POST /games/{game_id}/moves endpoint in services/game-api/src/api/games.py
- [ ] T045 [US1] Create POST /games/{game_id}/score endpoint in services/game-api/src/api/games.py
- [ ] T046 [P] [US1] Create MongoDB indexes for games collection in services/game-api/src/db/indexes.py

### Frontend Implementation for User Story 1

- [ ] T047 [P] [US1] Create Board component in web/src/components/board/Board.tsx (19x19 grid rendering)
- [ ] T048 [P] [US1] Create Stone component in web/src/components/board/Stone.tsx (black/white stone SVG)
- [ ] T049 [P] [US1] Create Grid component in web/src/components/board/Grid.tsx (intersection lines)
- [ ] T050 [US1] Implement board click handler in web/src/components/board/Board.tsx for stone placement (depends on T047)
- [ ] T051 [P] [US1] Create useGameState hook in web/src/hooks/useGameState.ts (local game state management)
- [ ] T052 [P] [US1] Create game API client in web/src/services/api/gameClient.ts (createGame, makeMove, scoreGame)
- [ ] T053 [US1] Create PlayPage component in web/src/pages/PlayPage.tsx integrating board and API (depends on T047-T052)
- [ ] T054 [P] [US1] Create MoveHistory component in web/src/components/game/MoveHistory.tsx (display move list)
- [ ] T055 [P] [US1] Create ScoreDisplay component in web/src/components/game/ScoreDisplay.tsx (show territory count)
- [ ] T056 [P] [US1] Add styling for board and stones in web/src/components/board/Board.module.css
- [ ] T057 [P] [US1] Write component tests for Board in web/src/components/board/Board.test.tsx

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - SGF Game File Playback (Priority: P2)

**Goal**: Enable users to upload and replay SGF files

**Independent Test**: Upload an SGF file, view metadata, step through moves forward/backward, explore variations

### Tests for User Story 2 (TDD - WRITE FIRST) ⚠️

- [ ] T058 [P] [US2] Write contract test for POST /sgf/upload in services/game-api/tests/contract/test_sgf_api.py
- [ ] T059 [P] [US2] Write contract test for GET /sgf/{sgf_id} in services/game-api/tests/contract/test_sgf_api.py
- [ ] T060 [P] [US2] Write unit tests for SGF parser in services/game-api/tests/unit/test_sgf_parser.py (metadata extraction, move parsing, variations)
- [ ] T061 [P] [US2] Write E2E test for SGF upload and playback in web/tests/e2e/sgf-viewer.spec.ts

### Backend Implementation for User Story 2

- [ ] T062 [P] [US2] Create SGFFile model schema in services/game-api/src/models/sgf_file.py
- [ ] T063 [US2] Implement SGF parser using python-sgf library in services/game-api/src/services/sgf_parser.py
- [ ] T064 [US2] Implement SGFRepository in services/game-api/src/repositories/sgf_repository.py
- [ ] T065 [US2] Implement SGFService for file upload and metadata extraction in services/game-api/src/services/sgf_service.py (depends on T063, T064)
- [ ] T066 [US2] Create POST /sgf/upload endpoint in services/game-api/src/api/sgf.py
- [ ] T067 [US2] Create GET /sgf/{sgf_id} endpoint in services/game-api/src/api/sgf.py
- [ ] T068 [US2] Create POST /sgf/{sgf_id}/convert endpoint to convert SGF to Game in services/game-api/src/api/sgf.py
- [ ] T069 [P] [US2] Add file size validation (10MB limit) in services/game-api/src/middleware/file_validator.py

### Frontend Implementation for User Story 2

- [ ] T070 [P] [US2] Create SGF upload component in web/src/components/sgf/SGFUpload.tsx (file input, drag-and-drop)
- [ ] T071 [P] [US2] Create SGFMetadata component in web/src/components/sgf/SGFMetadata.tsx (display player names, date, result)
- [ ] T072 [P] [US2] Create MoveNavigator component in web/src/components/sgf/MoveNavigator.tsx (prev/next buttons, slider)
- [ ] T073 [P] [US2] Create VariationSelector component in web/src/components/sgf/VariationSelector.tsx (choose variation paths)
- [ ] T074 [P] [US2] Create CommentDisplay component in web/src/components/sgf/CommentDisplay.tsx (show move comments)
- [ ] T075 [US2] Create SGFViewerPage component in web/src/pages/SGFViewerPage.tsx integrating all SGF components (depends on T070-T074)
- [ ] T076 [P] [US2] Create sgf API client in web/src/services/api/sgfClient.ts (uploadSGF, getSGF, convertToGame)
- [ ] T077 [P] [US2] Implement SGF playback logic in web/src/hooks/useSGFPlayback.ts (navigate moves, handle variations)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Game Recording and Replay (Priority: P3)

**Goal**: Automatically record games and enable replay

**Independent Test**: Play a game, save it, view history, replay saved game, export to SGF

### Tests for User Story 3 (TDD - WRITE FIRST) ⚠️

- [ ] T078 [P] [US3] Write contract test for GET /games (list user games) in services/game-api/tests/contract/test_games_api.py
- [ ] T079 [P] [US3] Write contract test for DELETE /games/{game_id} in services/game-api/tests/contract/test_games_api.py
- [ ] T080 [P] [US3] Write integration test for game save and replay in services/game-api/tests/integration/test_game_recording.py
- [ ] T081 [P] [US3] Write E2E test for game history and replay in web/tests/e2e/game-history.spec.ts

### Backend Implementation for User Story 3

- [ ] T082 [US3] Add comment field to Move model in services/game-api/src/models/move.py
- [ ] T083 [US3] Implement game list filtering in services/game-api/src/services/game_service.py (by status, date)
- [ ] T084 [US3] Implement game export to SGF in services/game-api/src/services/game_service.py
- [ ] T085 [US3] Create GET /games endpoint with pagination in services/game-api/src/api/games.py (depends on T083)
- [ ] T086 [US3] Create DELETE /games/{game_id} endpoint in services/game-api/src/api/games.py
- [ ] T087 [P] [US3] Add authorization check (user can only access their games) in services/game-api/src/middleware/auth.py

### Frontend Implementation for User Story 3

- [ ] T088 [P] [US3] Create GameHistoryList component in web/src/components/game/GameHistoryList.tsx (list saved games)
- [ ] T089 [P] [US3] Create GameSummaryCard component in web/src/components/game/GameSummaryCard.tsx (display game preview)
- [ ] T090 [P] [US3] Create GameFilterBar component in web/src/components/game/GameFilterBar.tsx (filter by status, date)
- [ ] T091 [P] [US3] Create CommentEditor component in web/src/components/game/CommentEditor.tsx (add comments to moves)
- [ ] T092 [P] [US3] Create ExportButton component in web/src/components/game/ExportButton.tsx (download as SGF)
- [ ] T093 [US3] Create HistoryPage component in web/src/pages/HistoryPage.tsx integrating history components (depends on T088-T092)
- [ ] T094 [P] [US3] Implement game replay logic in web/src/hooks/useGameReplay.ts (load game, navigate moves)
- [ ] T095 [P] [US3] Add save game dialog to PlayPage in web/src/pages/PlayPage.tsx (title input, save button)

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - AI Opponent Play (Priority: P4)

**Goal**: Enable playing against AI opponents at different strength levels

**Independent Test**: Start game vs AI, make moves, verify AI responds with legal moves, select different AI snapshots

### Tests for User Story 4 (TDD - WRITE FIRST) ⚠️

- [ ] T096 [P] [US4] Write contract test for POST /inference in services/training/tests/contract/test_inference_api.py
- [ ] T097 [P] [US4] Write contract test for GET /snapshots in services/training/tests/contract/test_snapshots_api.py
- [ ] T098 [P] [US4] Write unit tests for neural network model in services/training/tests/unit/test_model.py
- [ ] T099 [P] [US4] Write integration test for AI vs AI game in services/game-api/tests/integration/test_ai_game.py
- [ ] T100 [P] [US4] Write E2E test for playing vs AI in web/tests/e2e/ai-game.spec.ts

### Backend Implementation for User Story 4

#### Training Service - AI Infrastructure

- [ ] T101 [P] [US4] Create TrainingSession model schema in services/training/src/models/training_session.py
- [ ] T102 [P] [US4] Create TrainingSnapshot model schema in services/training/src/models/training_snapshot.py
- [ ] T103 [US4] Implement Go neural network architecture in services/training/src/models/go_network.py (residual blocks, policy/value heads)
- [ ] T104 [US4] Implement model checkpoint save/load in services/training/src/utils/checkpoint.py (depends on T103)
- [ ] T105 [US4] Implement board state to tensor conversion in services/training/src/inference/board_encoder.py
- [ ] T106 [US4] Implement inference logic in services/training/src/inference/inference_engine.py (depends on T103, T105)
- [ ] T107 [US4] Create POST /inference endpoint in services/training/src/api/inference.py (depends on T106)
- [ ] T108 [US4] Create GET /snapshots endpoint in services/training/src/api/snapshots.py
- [ ] T109 [US4] Create GET /snapshots/{snapshot_id} endpoint in services/training/src/api/snapshots.py
- [ ] T110 [P] [US4] Implement snapshot repository in services/training/src/repositories/snapshot_repository.py

#### Game API - AI Integration

- [ ] T111 [US4] Add ai_snapshot_id field to Player sub-document in services/game-api/src/models/game.py
- [ ] T112 [US4] Implement AI move request to Training Service in services/game-api/src/services/ai_client.py
- [ ] T113 [US4] Update GameService.make_move() to request AI move when needed in services/game-api/src/services/game_service.py (depends on T112)
- [ ] T114 [US4] Add AI hint endpoint POST /games/{game_id}/hint in services/game-api/src/api/games.py

### Frontend Implementation for User Story 4

- [ ] T115 [P] [US4] Create AIOpponentSelector component in web/src/components/ai/AIOpponentSelector.tsx (choose snapshot)
- [ ] T116 [P] [US4] Create AIThinkingIndicator component in web/src/components/ai/AIThinkingIndicator.tsx (show AI is thinking)
- [ ] T117 [P] [US4] Create HintButton component in web/src/components/game/HintButton.tsx (request AI suggestion)
- [ ] T118 [P] [US4] Create training API client in web/src/services/api/trainingClient.ts (getSnapshots, getSnapshotDetails)
- [ ] T119 [US4] Update PlayPage to support AI opponent mode in web/src/pages/PlayPage.tsx (depends on T115-T118)
- [ ] T120 [P] [US4] Implement AI move polling logic in web/src/hooks/useAIOpponent.ts (wait for AI response)

**Checkpoint**: At this point, User Stories 1-4 should all work independently (AI games playable)

---

## Phase 7: User Story 5 - AI Training Visualization (Priority: P5)

**Goal**: Visualize neural network training progression

**Independent Test**: Run training session, capture snapshots, view training timeline, visualize weight heatmaps, compare snapshots

### Tests for User Story 5 (TDD - WRITE FIRST) ⚠️

- [ ] T121 [P] [US5] Write contract test for POST /training/sessions in services/training/tests/contract/test_training_api.py
- [ ] T122 [P] [US5] Write contract test for GET /training/sessions/{session_id}/metrics in services/training/tests/contract/test_training_api.py
- [ ] T123 [P] [US5] Write contract test for GET /snapshots/{snapshot_id}/weights in services/training/tests/contract/test_snapshots_api.py
- [ ] T124 [P] [US5] Write unit tests for training loop in services/training/tests/unit/test_training_loop.py
- [ ] T125 [P] [US5] Write unit tests for snapshot capture in services/training/tests/unit/test_snapshot_capture.py

### Backend Implementation for User Story 5

#### Training Service - Training Infrastructure

- [ ] T126 [US5] Implement self-play game generator in services/training/src/training/self_play.py
- [ ] T127 [US5] Implement training data collector in services/training/src/training/data_collector.py (depends on T126)
- [ ] T128 [US5] Implement training loop in services/training/src/training/trainer.py (depends on T103, T127)
- [ ] T129 [US5] Implement snapshot capture logic in services/training/src/snapshots/snapshot_manager.py (every 5k games)
- [ ] T130 [US5] Implement training metrics tracking in services/training/src/training/metrics_tracker.py (win rate, loss, ELO)
- [ ] T131 [US5] Implement weight extraction for visualization in services/training/src/visualization/weight_extractor.py
- [ ] T132 [US5] Create POST /training/sessions endpoint in services/training/src/api/training.py (depends on T128)
- [ ] T133 [US5] Create GET /training/sessions endpoint in services/training/src/api/training.py
- [ ] T134 [US5] Create GET /training/sessions/{session_id} endpoint in services/training/src/api/training.py
- [ ] T135 [US5] Create POST /training/sessions/{session_id}/pause endpoint in services/training/src/api/training.py
- [ ] T136 [US5] Create POST /training/sessions/{session_id}/resume endpoint in services/training/src/api/training.py
- [ ] T137 [US5] Create GET /training/sessions/{session_id}/metrics endpoint in services/training/src/api/training.py
- [ ] T138 [US5] Create GET /snapshots/{snapshot_id}/weights endpoint in services/training/src/api/snapshots.py (depends on T131)
- [ ] T139 [US5] Create POST /snapshots/compare endpoint in services/training/src/api/snapshots.py
- [ ] T140 [P] [US5] Integrate TensorBoard for metrics logging in services/training/src/training/trainer.py

### Frontend Implementation for User Story 5

- [ ] T141 [P] [US5] Create TrainingTimeline component in web/src/components/visualization/TrainingTimeline.tsx (list snapshots chronologically)
- [ ] T142 [P] [US5] Create MetricsChart component in web/src/components/visualization/MetricsChart.tsx (line charts for loss, win rate)
- [ ] T143 [P] [US5] Create WeightHeatmap component in web/src/components/visualization/WeightHeatmap.tsx (display layer weights)
- [ ] T144 [P] [US5] Create LayerSelector component in web/src/components/visualization/LayerSelector.tsx (choose network layer)
- [ ] T145 [P] [US5] Create SnapshotComparison component in web/src/components/visualization/SnapshotComparison.tsx (side-by-side comparison)
- [ ] T146 [P] [US5] Create TrainingControlPanel component in web/src/components/visualization/TrainingControlPanel.tsx (start, pause, resume)
- [ ] T147 [US5] Create TrainingPage component in web/src/pages/TrainingPage.tsx integrating visualization components (depends on T141-T146)
- [ ] T148 [P] [US5] Implement training session API client in web/src/services/api/trainingClient.ts (startSession, getMetrics, getWeights)
- [ ] T149 [P] [US5] Implement weight visualization data processing in web/src/utils/visualizationUtils.ts (normalize weights for heatmap)
- [ ] T150 [P] [US5] Add Recharts library integration for metrics charts in web/src/components/visualization/MetricsChart.tsx

**Checkpoint**: At this point, User Stories 1-5 should all work independently (training visualization functional)

---

## Phase 8: User Story 6 - Android Mobile Experience (Priority: P6)

**Goal**: Replicate all web features on Android

**Independent Test**: Install Android app, login, play game, upload SGF, record game, view training viz - all features match web

### Tests for User Story 6 (TDD - WRITE FIRST) ⚠️

- [ ] T151 [P] [US6] Write E2E test for Android login in mobile/e2e/auth.e2e.js
- [ ] T152 [P] [US6] Write E2E test for Android game play in mobile/e2e/game.e2e.js
- [ ] T153 [P] [US6] Write E2E test for Android SGF upload in mobile/e2e/sgf.e2e.js
- [ ] T154 [P] [US6] Write component tests for mobile Board in mobile/src/components/board/Board.test.tsx

### Mobile Implementation for User Story 6

#### Shared Components (can be adapted from web)

- [ ] T155 [P] [US6] Create API client utilities in mobile/src/services/api/apiClient.ts (shared with web logic)
- [ ] T156 [P] [US6] Create auth API client in mobile/src/services/api/authClient.ts
- [ ] T157 [P] [US6] Create game API client in mobile/src/services/api/gameClient.ts
- [ ] T158 [P] [US6] Create sgf API client in mobile/src/services/api/sgfClient.ts
- [ ] T159 [P] [US6] Create training API client in mobile/src/services/api/trainingClient.ts

#### Mobile-Specific UI Components

- [ ] T160 [P] [US6] Create mobile Board component in mobile/src/components/board/Board.tsx (touch-optimized)
- [ ] T161 [P] [US6] Create mobile Stone component in mobile/src/components/board/Stone.tsx (using react-native-svg)
- [ ] T162 [P] [US6] Create mobile Grid component in mobile/src/components/board/Grid.tsx
- [ ] T163 [P] [US6] Create mobile MoveHistory component in mobile/src/components/game/MoveHistory.tsx (FlatList)
- [ ] T164 [P] [US6] Create mobile GameHistoryList in mobile/src/components/game/GameHistoryList.tsx
- [ ] T165 [P] [US6] Create mobile SGFUpload component in mobile/src/components/sgf/SGFUpload.tsx (file picker)
- [ ] T166 [P] [US6] Create mobile MetricsChart component in mobile/src/components/visualization/MetricsChart.tsx (react-native-charts)
- [ ] T167 [P] [US6] Create mobile WeightHeatmap component in mobile/src/components/visualization/WeightHeatmap.tsx

#### Mobile Screens

- [ ] T168 [P] [US6] Create LoginScreen in mobile/src/screens/LoginScreen.tsx
- [ ] T169 [P] [US6] Create RegisterScreen in mobile/src/screens/RegisterScreen.tsx
- [ ] T170 [US6] Create PlayScreen in mobile/src/screens/PlayScreen.tsx (depends on T160-T163)
- [ ] T171 [US6] Create HistoryScreen in mobile/src/screens/HistoryScreen.tsx (depends on T164)
- [ ] T172 [US6] Create SGFViewerScreen in mobile/src/screens/SGFViewerScreen.tsx (depends on T165)
- [ ] T173 [US6] Create TrainingScreen in mobile/src/screens/TrainingScreen.tsx (depends on T166, T167)
- [ ] T174 [US6] Create ProfileScreen in mobile/src/screens/ProfileScreen.tsx

#### Navigation & State Management

- [ ] T175 [US6] Set up React Navigation with tab navigator in mobile/src/navigation/AppNavigator.tsx
- [ ] T176 [P] [US6] Implement AsyncStorage for local game caching in mobile/src/utils/storage.ts
- [ ] T177 [P] [US6] Implement offline game replay support in mobile/src/hooks/useOfflineGames.ts
- [ ] T178 [P] [US6] Add touch gesture handlers for board in mobile/src/components/board/Board.tsx (pinch-zoom, pan)

#### Platform-Specific Features

- [ ] T179 [P] [US6] Configure Android manifest permissions in mobile/android/app/src/main/AndroidManifest.xml
- [ ] T180 [P] [US6] Configure Android build.gradle with release signing in mobile/android/app/build.gradle
- [ ] T181 [P] [US6] Add Android splash screen in mobile/android/app/src/main/res/
- [ ] T182 [P] [US6] Implement Android deep linking for game sharing in mobile/android/app/src/main/AndroidManifest.xml

**Checkpoint**: All user stories should now be independently functional on both web and Android

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T183 [P] Add input validation middleware for all API endpoints in services/game-api/src/middleware/validation.py
- [ ] T184 [P] Implement rate limiting middleware in services/game-api/src/middleware/rate_limiter.py (100 req/min per user)
- [ ] T185 [P] Add request ID tracking for distributed tracing in services/game-api/src/middleware/request_id.py
- [ ] T186 [P] Implement graceful shutdown for training service in services/training/src/main.py (save checkpoint on SIGTERM)
- [ ] T187 [P] Add Prometheus metrics endpoints in services/game-api/src/api/metrics.py
- [ ] T188 [P] Add Prometheus metrics endpoints in services/training/src/api/metrics.py
- [ ] T189 [P] Create API documentation using FastAPI's automatic OpenAPI generation
- [ ] T190 [P] Add security headers middleware (HSTS, CSP) in services/game-api/src/middleware/security.py
- [ ] T191 [P] Implement connection pooling optimization for MongoDB in services/game-api/src/db/connection.py
- [ ] T192 [P] Add web accessibility features (ARIA labels, keyboard navigation) across web/src/components/
- [ ] T193 [P] Optimize bundle size with code splitting in web/src/App.tsx (lazy load training page)
- [ ] T194 [P] Add web PWA manifest for installability in web/public/manifest.json
- [ ] T195 [P] Implement error boundary components in web/src/components/ErrorBoundary.tsx
- [ ] T196 [P] Add loading skeletons for better UX in web/src/components/Loading.tsx
- [ ] T197 [P] Implement CI/CD pipeline config in .github/workflows/ci.yml (run tests, build Docker images)
- [ ] T198 Run quickstart.md validation (verify all setup steps work)
- [ ] T199 Performance audit: Verify <200ms API response, <100ms UI response, <10s AI inference
- [ ] T200 Security audit: Check OWASP Top 10 vulnerabilities, JWT implementation, input validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-8)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5 → P6)
- **Polish (Phase 9)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories (independent)
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Builds on US1 but independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Requires training infrastructure but independent of US1-3
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - Independent training visualization
- **User Story 6 (P6)**: Depends on US1-5 being stable (replicates web features on Android)

### Within Each User Story

- Tests (TDD) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, User Stories 1-5 can start in parallel (US6 waits for US1-5)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (TDD):
Task T029: "Write contract test for POST /games"
Task T030: "Write contract test for POST /games/{game_id}/moves"
Task T031: "Write contract test for POST /games/{game_id}/score"
Task T032: "Write unit tests for Go rules engine"
Task T033: "Write integration test for full game flow"
Task T034: "Write E2E test for web board UI"

# All tests should FAIL initially (no implementation yet)

# Launch all models for User Story 1 together:
Task T035: "Create Game model schema"
Task T036: "Create Move model schema"

# Launch all parallel frontend components together:
Task T047: "Create Board component"
Task T048: "Create Stone component"
Task T049: "Create Grid component"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
   - Write ALL tests first (T029-T034)
   - Verify tests FAIL
   - Implement backend (T035-T046)
   - Implement frontend (T047-T057)
   - Verify tests PASS
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Add User Story 6 → Test independently → Deploy/Demo
8. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Go Board)
   - Developer B: User Story 2 (SGF Playback)
   - Developer C: User Story 5 (Training Infrastructure)
   - Developer D: User Story 4 (AI Opponent) - starts after training infrastructure basics
3. Stories complete and integrate independently
4. Final: Developer E tackles User Story 6 (Android) after US1-5 stable

---

## Notes

- [P] tasks = different files, no dependencies on incomplete tasks
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- **TDD MANDATORY**: Verify tests fail before implementing (constitution principle IV)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Summary

**Total Tasks**: 200
**Tasks per User Story**:
- Setup: 10 tasks
- Foundational: 18 tasks (BLOCKING)
- User Story 1 (P1): 29 tasks (6 tests + 23 implementation)
- User Story 2 (P2): 20 tasks (4 tests + 16 implementation)
- User Story 3 (P3): 18 tasks (4 tests + 14 implementation)
- User Story 4 (P4): 26 tasks (5 tests + 21 implementation)
- User Story 5 (P5): 30 tasks (5 tests + 25 implementation)
- User Story 6 (P6): 31 tasks (4 tests + 27 implementation)
- Polish: 18 tasks

**Parallel Opportunities**: 132 tasks marked [P] can be executed in parallel (66% parallelizable)

**MVP Scope**: User Story 1 (29 tasks after Setup + Foundational) - delivers playable Go game

**Test Coverage**: 28 test tasks across all user stories (TDD enforced per constitution)

**Independent Test Criteria**:
- US1: Place stones, capture, score game
- US2: Upload SGF, replay with variations
- US3: Save game, view history, replay
- US4: Play vs AI, select snapshot, get hints
- US5: Run training, view metrics, compare snapshots
- US6: All web features work on Android

**Next Step**: Begin implementation starting with Phase 1 (Setup), then Phase 2 (Foundational), then User Story 1!
