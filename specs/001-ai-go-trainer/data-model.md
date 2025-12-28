# Data Model: AI Go Training Platform

**Feature**: AI Go Training Platform
**Date**: 2025-12-19
**Status**: Phase 1 Complete

## Overview

This document defines the data entities, relationships, and validation rules for the AI Go Training Platform. The model supports game playing, SGF file management, AI training visualization, and cross-platform user data.

## Entity Relationship Diagram

```
User
  ├── has many → Game (as player)
  ├── has many → SGFFile (uploaded)
  └── has many → TrainingSession (created by)

Game
  ├── contains many → Move
  ├── references → User (player1, player2)
  ├── references → AIModel (if AI opponent)
  └── uses → Board (current state)

TrainingSession
  ├── creates many → TrainingSnapshot
  ├── belongs to → User (creator)
  └── tracks → metrics over time

TrainingSnapshot
  ├── belongs to → TrainingSession
  ├── becomes → AIModel (playable)
  └── references → file system (model weights)

SGFFile
  ├── belongs to → User (uploader)
  └── parses to → Game (for replay)

Board
  ├── embedded in → Game
  └── represents current position

Move
  ├── embedded in → Game (array)
  └── references optional → Move (for variations)
```

---

## Entities

### 1. User

Represents a person using the platform with authentication credentials and preferences.

**Collection**: `users`

**Fields**:

| Field | Type | Required | Description | Validation |
|-------|------|----------|-------------|------------|
| `_id` | ObjectId | Yes | MongoDB primary key | Auto-generated |
| `email` | string | Yes | User email address | Valid email format, unique index |
| `username` | string | Yes | Display name | 3-30 chars, alphanumeric + underscore, unique |
| `password_hash` | string | Yes | Bcrypt hashed password | Bcrypt hash (never store plain password) |
| `created_at` | datetime | Yes | Account creation timestamp | ISO 8601 datetime |
| `last_login` | datetime | No | Last login timestamp | ISO 8601 datetime |
| `preferences` | object | No | User preferences | See Preferences sub-document |
| `is_active` | boolean | Yes | Account active status | Default: true |
| `roles` | array[string] | Yes | User roles | Default: ["user"], possible: ["user", "admin"] |

**Preferences Sub-document**:
```json
{
  "default_board_size": 19,           // 9, 13, or 19
  "notation_style": "numeric",        // "numeric" or "alphabetic"
  "show_coordinates": true,
  "sound_enabled": true,
  "theme": "light"                    // "light" or "dark"
}
```

**Indexes**:
- `email`: unique
- `username`: unique
- `created_at`: -1 (descending, for recent users query)

**Validation Rules**:
- Email must be valid format and unique
- Username must be 3-30 characters, alphanumeric plus underscore
- Password must be at least 8 characters (enforced before hashing)

---

### 2. Game

Represents a Go game instance with complete move history and game state.

**Collection**: `games`

**Fields**:

| Field | Type | Required | Description | Validation |
|-------|------|----------|-------------|------------|
| `_id` | ObjectId | Yes | MongoDB primary key | Auto-generated |
| `user_id` | ObjectId | Yes | Reference to User (owner) | Foreign key to users._id |
| `game_type` | string | Yes | Type of game | Enum: ["human_vs_human", "human_vs_ai", "ai_vs_ai"] |
| `board_size` | integer | Yes | Board dimension | 9, 13, or 19 |
| `player_black` | object | Yes | Black player info | See Player sub-document |
| `player_white` | object | Yes | White player info | See Player sub-document |
| `moves` | array[Move] | Yes | Ordered list of moves | See Move sub-document |
| `current_turn` | string | Yes | Current player | "black" or "white" |
| `game_status` | string | Yes | Game state | Enum: ["in_progress", "completed", "abandoned"] |
| `result` | object | No | Game outcome | See Result sub-document (only if completed) |
| `created_at` | datetime | Yes | Game start time | ISO 8601 datetime |
| `updated_at` | datetime | Yes | Last move time | ISO 8601 datetime |
| `tags` | array[string] | No | User-defined tags | Max 10 tags, each max 20 chars |
| `title` | string | No | User-given title | Max 100 chars |
| `is_public` | boolean | Yes | Publicly viewable | Default: false |

**Player Sub-document**:
```json
{
  "type": "human",                    // "human" or "ai"
  "name": "Player Name",             // Display name
  "user_id": ObjectId,               // If human, reference to users._id
  "ai_snapshot_id": ObjectId         // If AI, reference to training_snapshots._id
}
```

**Move Sub-document**:
```json
{
  "move_number": 1,                  // 1-indexed move number
  "color": "black",                  // "black" or "white"
  "position": {                      // null for pass move
    "row": 3,                        // 0-18 for 19x19 board
    "col": 3                         // 0-18 for 19x19 board
  },
  "captured_stones": [               // Stones captured by this move
    {"row": 3, "col": 4},
    {"row": 3, "col": 5}
  ],
  "timestamp": "2025-12-19T10:30:00Z",
  "comment": "Good move!",           // Optional user comment
  "is_pass": false                   // True if pass move
}
```

**Result Sub-document**:
```json
{
  "winner": "black",                 // "black", "white", or "draw"
  "method": "resignation",           // "resignation", "score", "timeout", "draw"
  "score": {                         // Only if method is "score"
    "black": 185.5,                  // Territory + captures
    "white": 180.0,
    "komi": 7.5                      // Compensation for white
  }
}
```

**Indexes**:
- `user_id, created_at: -1`: User's games sorted by date
- `game_status`: Filter in-progress games
- `tags`: Search by tag
- `is_public, created_at: -1`: Public games feed

**Validation Rules**:
- `board_size` must be 9, 13, or 19
- Move positions must be within board bounds (0 to board_size-1)
- Move numbers must be sequential
- Colors must alternate between black and white
- Cannot place stone on occupied intersection

---

### 3. SGFFile

Represents an uploaded SGF (Smart Game Format) file with parsed metadata.

**Collection**: `sgf_files`

**Fields**:

| Field | Type | Required | Description | Validation |
|-------|------|----------|-------------|------------|
| `_id` | ObjectId | Yes | MongoDB primary key | Auto-generated |
| `user_id` | ObjectId | Yes | Reference to User (uploader) | Foreign key to users._id |
| `filename` | string | Yes | Original filename | Max 255 chars, .sgf extension |
| `file_size` | integer | Yes | File size in bytes | Max 10MB (10485760 bytes) |
| `file_url` | string | No | URL to file storage | S3/GCS URL or local path |
| `sgf_content` | string | Yes | Raw SGF content | Max 10MB |
| `metadata` | object | Yes | Parsed SGF properties | See SGF Metadata sub-document |
| `uploaded_at` | datetime | Yes | Upload timestamp | ISO 8601 datetime |
| `game_id` | ObjectId | No | Created Game from SGF | Reference to games._id (if converted) |

**SGF Metadata Sub-document**:
```json
{
  "game_name": "AlphaGo vs Lee Sedol - Game 4",
  "player_black": "Lee Sedol",
  "player_white": "AlphaGo",
  "black_rank": "9 dan",
  "white_rank": "?",
  "result": "W+Resign",
  "date": "2016-03-13",
  "event": "Google DeepMind Challenge Match",
  "place": "Seoul, Korea",
  "komi": "7.5",
  "board_size": 19,
  "ruleset": "Chinese",
  "total_moves": 180,
  "has_variations": true,
  "has_comments": true
}
```

**Indexes**:
- `user_id, uploaded_at: -1`: User's SGF files by date
- `metadata.player_black, metadata.player_white`: Search by player names
- `metadata.event`: Search by event/tournament

**Validation Rules**:
- File size must not exceed 10MB
- SGF content must be valid SGF format (parseable)
- Board size must be 9, 13, or 19

---

### 4. TrainingSession

Represents a continuous AI training run that generates multiple snapshots.

**Collection**: `training_sessions`

**Fields**:

| Field | Type | Required | Description | Validation |
|-------|------|----------|-------------|------------|
| `_id` | ObjectId | Yes | MongoDB primary key | Auto-generated |
| `session_name` | string | Yes | Training session identifier | Unique, max 100 chars |
| `user_id` | ObjectId | Yes | User who started training | Foreign key to users._id |
| `started_at` | datetime | Yes | Training start time | ISO 8601 datetime |
| `completed_at` | datetime | No | Training end time | ISO 8601 datetime (null if running) |
| `status` | string | Yes | Training status | Enum: ["running", "paused", "completed", "failed"] |
| `config` | object | Yes | Training hyperparameters | See Training Config sub-document |
| `metrics` | object | Yes | Aggregated training metrics | See Metrics sub-document |
| `total_games_played` | integer | Yes | Total self-play games | Non-negative integer |
| `snapshot_interval` | integer | Yes | Games between snapshots | Default: 5000 |
| `error_message` | string | No | Error details if failed | Max 500 chars |

**Training Config Sub-document**:
```json
{
  "board_size": 19,
  "num_residual_blocks": 10,
  "learning_rate": 0.001,
  "batch_size": 256,
  "optimizer": "adam",
  "policy_loss_weight": 1.0,
  "value_loss_weight": 1.0,
  "l2_regularization": 0.0001
}
```

**Metrics Sub-document**:
```json
{
  "current_elo": 1200,               // Estimated Elo rating
  "win_rate": 0.53,                  // Win rate vs previous version
  "avg_policy_loss": 2.34,
  "avg_value_loss": 0.56,
  "games_per_hour": 125.5
}
```

**Indexes**:
- `user_id, started_at: -1`: User's training sessions by date
- `status`: Filter active training sessions
- `session_name`: unique

**Validation Rules**:
- `session_name` must be unique
- `snapshot_interval` must be positive integer (minimum 100 games)
- `board_size` must be 9, 13, or 19

---

### 5. TrainingSnapshot

Represents a captured state of the AI model at a specific training checkpoint.

**Collection**: `training_snapshots`

**Fields**:

| Field | Type | Required | Description | Validation |
|-------|------|----------|-------------|------------|
| `_id` | ObjectId | Yes | MongoDB primary key | Auto-generated |
| `training_session_id` | ObjectId | Yes | Parent training session | Foreign key to training_sessions._id |
| `snapshot_name` | string | Yes | Human-readable name | "Snapshot at 5000 games" |
| `games_played` | integer | Yes | Total games when captured | Non-negative, matches interval |
| `created_at` | datetime | Yes | Snapshot capture time | ISO 8601 datetime |
| `model_file_path` | string | Yes | Path to .pth file | Local path or S3 URL |
| `model_size_bytes` | integer | Yes | Compressed file size | In bytes |
| `metrics` | object | Yes | Performance at this point | See Snapshot Metrics sub-document |
| `is_playable` | boolean | Yes | Available as AI opponent | Default: true |
| `notes` | string | No | User annotations | Max 500 chars |

**Snapshot Metrics Sub-document**:
```json
{
  "elo_rating": 1250,
  "win_rate_vs_previous": 0.55,
  "policy_loss": 2.10,
  "value_loss": 0.48,
  "avg_move_time_ms": 8500,
  "test_game_results": {             // Results from evaluation games
    "wins": 55,
    "losses": 45,
    "draws": 0
  }
}
```

**Indexes**:
- `training_session_id, games_played`: Snapshots by training session
- `created_at: -1`: Recent snapshots
- `is_playable`: Filter available AI opponents

**Validation Rules**:
- `games_played` must be multiple of `snapshot_interval` (from parent session)
- `model_file_path` must point to valid file
- `model_size_bytes` should not exceed 500MB (warning if larger)

---

### 6. AIModel (Virtual Entity)

AIModel is not a separate collection but represents a TrainingSnapshot that is loaded into memory for gameplay. When a user selects an AI opponent, the system loads the corresponding TrainingSnapshot's model weights.

**Representation**:
- In API responses, presented as AIModel with `snapshot_id`, `name`, `strength` (ELO)
- In memory: PyTorch model loaded from snapshot's `model_file_path`

---

### 7. Board (Embedded Entity)

Board state is embedded within Game documents as computed state, not stored separately. It can be reconstructed by replaying moves.

**Runtime Representation** (not stored directly):
```python
{
  "size": 19,
  "grid": [[None, None, ...],        # 19x19 array
           [None, "black", ...],      # None, "black", or "white"
           ...],
  "captured": {
    "black": 12,                      # Stones captured by black
    "white": 8                        # Stones captured by white
  },
  "ko_point": {"row": 3, "col": 5},  # Last ko position, null if no ko
  "move_number": 150
}
```

---

## Relationships

### User → Game (One-to-Many)
- A user can create/own many games
- `games.user_id` references `users._id`
- Cascade delete: When user deleted, optionally delete or anonymize their games

### User → SGFFile (One-to-Many)
- A user can upload many SGF files
- `sgf_files.user_id` references `users._id`
- Cascade delete: When user deleted, delete their uploaded SGF files

### User → TrainingSession (One-to-Many)
- A user can start multiple training sessions
- `training_sessions.user_id` references `users._id`
- Cascade delete: When user deleted, keep training sessions (educational value)

### TrainingSession → TrainingSnapshot (One-to-Many)
- A training session creates many snapshots (one per interval)
- `training_snapshots.training_session_id` references `training_sessions._id`
- Cascade delete: When session deleted, delete associated snapshots and model files

### Game → AIModel (Many-to-One)
- A game may reference an AI opponent (via snapshot)
- `games.player_black.ai_snapshot_id` or `games.player_white.ai_snapshot_id` references `training_snapshots._id`
- No cascade: If snapshot deleted, game retains snapshot_id but marks AI as unavailable

### SGFFile → Game (One-to-One, optional)
- An SGF file may be converted to a Game for replay
- `sgf_files.game_id` references `games._id`
- Optional relationship: Not all SGF files become games (user may just view without saving)

---

## Data Validation Rules

### Cross-Entity Validation

1. **Game Move Validation**:
   - Move positions must be within board bounds: `0 <= row, col < board_size`
   - No two moves at same position unless stone was captured
   - Ko rule: Cannot immediately recapture a single stone
   - Alternating colors: Black → White → Black → ...

2. **Training Snapshot Intervals**:
   - Snapshots must be at multiples of `training_session.snapshot_interval`
   - Example: If interval is 5000, valid snapshots: 5000, 10000, 15000, ...

3. **User Authorization**:
   - User can only modify games where `games.user_id` equals their user_id
   - Exception: Public games (`is_public: true`) are readable by all

4. **AI Opponent Availability**:
   - Can only select AI opponent if `training_snapshot.is_playable` is true
   - Snapshot must have `model_file_path` pointing to valid file

### State Transitions

**Game Status Transitions**:
```
"in_progress" → "completed" (when game ends)
"in_progress" → "abandoned" (if user abandons)
"completed" ⟼ (immutable)
"abandoned" ⟼ (immutable)
```

**Training Session Status Transitions**:
```
"running" → "paused" (user pauses)
"running" → "completed" (training finishes)
"running" → "failed" (error occurs)
"paused" → "running" (user resumes)
"completed" ⟼ (immutable)
"failed" ⟼ (immutable)
```

---

## Storage Estimates

**Assumptions**:
- 10,000 users
- Average 100 games per user
- Average 200 moves per game
- 10 training sessions with 20 snapshots each

**Calculations**:

| Collection | Documents | Avg Doc Size | Total Size |
|------------|-----------|--------------|------------|
| `users` | 10,000 | 1 KB | 10 MB |
| `games` | 1,000,000 | 50 KB (200 moves × 250 bytes) | 50 GB |
| `sgf_files` | 50,000 | 100 KB | 5 GB |
| `training_sessions` | 10 | 10 KB | 100 KB |
| `training_snapshots` | 200 | 5 KB | 1 MB |
| **Total MongoDB** | | | **~55 GB** |
| **Model Files** (file system) | 200 | 300 MB compressed | **60 GB** |
| **Grand Total** | | | **~115 GB** |

**Scaling Considerations**:
- Games collection will grow linearly with user activity
- Implement retention policy: Archive games older than 2 years
- Model snapshots: Delete snapshots older than 6 months except milestones (5k, 10k, 50k, 100k games)

---

## API Data Transfer Objects (DTOs)

### GameDTO (API Response)
```json
{
  "id": "507f1f77bcf86cd799439011",
  "user_id": "507f191e810c19729de860ea",
  "game_type": "human_vs_ai",
  "board_size": 19,
  "player_black": {
    "name": "Alice",
    "type": "human"
  },
  "player_white": {
    "name": "AI Snapshot 10k",
    "type": "ai"
  },
  "moves": [...],
  "current_turn": "black",
  "status": "in_progress",
  "created_at": "2025-12-19T10:00:00Z",
  "title": "Practice game with AI"
}
```

### TrainingSnapshotDTO (API Response)
```json
{
  "id": "507f1f77bcf86cd799439012",
  "name": "Snapshot at 10,000 games",
  "games_played": 10000,
  "elo_rating": 1400,
  "created_at": "2025-12-19T08:00:00Z",
  "is_playable": true,
  "performance_summary": "Win rate: 60% vs previous version"
}
```

---

## Summary

**Total Collections**: 5 (users, games, sgf_files, training_sessions, training_snapshots)
**Embedded Entities**: 2 (Move, Board)
**Virtual Entities**: 1 (AIModel - represented by TrainingSnapshot)

**Key Design Decisions**:
1. Embed moves within Game (not separate collection) for atomic reads
2. Store model files on file system, only metadata in MongoDB
3. Separate TrainingSession and TrainingSnapshot for flexible snapshot management
4. Use references (not embedding) for User relationships to avoid data duplication

**Next Step**: Generate OpenAPI contracts in [contracts/](./contracts/) directory
