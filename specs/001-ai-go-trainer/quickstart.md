# Quick Start Guide: AI Go Training Platform

**Feature**: AI Go Training Platform
**Date**: 2025-12-19
**Last Updated**: 2025-12-19

## Overview

This guide helps developers set up and run the AI Go Training Platform locally. Follow these steps to get the entire system running, including:
- Game API (FastAPI)
- Training Service (PyTorch)
- Web Frontend (React)
- Mobile App (React Native for Android)

**Estimated Setup Time**: 30-45 minutes (excluding AI training time)

---

## Prerequisites

### Required Software

| Tool | Minimum Version | Purpose | Installation |
|------|----------------|---------|--------------|
| Python | 3.11+ | Backend services | https://python.org |
| Node.js | 18+ | Frontend development | https://nodejs.org |
| Docker | 20.10+ | MongoDB container | https://docker.com |
| Docker Compose | 2.0+ | Service orchestration | Included with Docker Desktop |
| Git | 2.30+ | Version control | https://git-scm.com |

### Optional (for AI Training)

| Tool | Purpose | Notes |
|------|---------|-------|
| NVIDIA GPU | Accelerate AI training | CUDA 11.8+ required |
| CUDA Toolkit | GPU compute | https://developer.nvidia.com/cuda-toolkit |
| Android Studio | Mobile development | For Android emulator |
| Android Device | Mobile testing | Android 8.0+ (API 26+) |

### Check Prerequisites

```bash
# Verify installations
python3 --version  # Should be 3.11 or higher
node --version     # Should be 18 or higher
docker --version   # Should be 20.10 or higher
git --version      # Should be 2.30 or higher

# Check if GPU is available (optional)
nvidia-smi         # Should show GPU info if available
```

---

## Step 1: Clone Repository and Install Dependencies

### 1.1 Clone Repository

```bash
git clone https://github.com/your-org/go-wizard.git
cd go-wizard
```

### 1.2 Start MongoDB

```bash
# Start MongoDB in Docker container
docker-compose up -d mongodb

# Verify MongoDB is running
docker ps | grep mongodb
```

Expected output:
```
CONTAINER ID   IMAGE     COMMAND                  STATUS       PORTS
abc123         mongo     "docker-entrypoint.s…"   Up 10s       0.0.0.0:27017->27017/tcp
```

### 1.3 Install Backend Dependencies

```bash
# Game API dependencies
cd services/game-api
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cd ../..

# Training Service dependencies
cd services/training
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cd ../..
```

### 1.4 Install Frontend Dependencies

```bash
# Web frontend
cd web
npm install
cd ..

# Mobile app
cd mobile
npm install
cd ..
```

---

## Step 2: Configuration

### 2.1 Environment Variables

Create `.env` files for each service:

**`services/game-api/.env`**:
```bash
# MongoDB connection
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB_NAME=gowizard

# JWT secrets (change in production!)
JWT_SECRET=your-secret-key-here-change-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7

# Training service URL
TRAINING_SERVICE_URL=http://localhost:8001

# CORS origins
CORS_ORIGINS=http://localhost:3000,http://localhost:8081

# API settings
API_V1_PREFIX=/api/v1
LOG_LEVEL=INFO
```

**`services/training/.env`**:
```bash
# MongoDB connection
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB_NAME=gowizard

# Model storage
MODEL_STORAGE_PATH=./models
SNAPSHOT_COMPRESSION=true

# Training settings
DEFAULT_DEVICE=cuda  # Use 'cpu' if no GPU
INFERENCE_BATCH_SIZE=32

# API settings
API_V1_PREFIX=/api/v1
LOG_LEVEL=INFO
```

**`web/.env`**:
```bash
# API endpoints
REACT_APP_GAME_API_URL=http://localhost:8000/api/v1
REACT_APP_TRAINING_API_URL=http://localhost:8001/api/v1
```

**`mobile/.env`**:
```bash
# API endpoints (use your machine's IP, not localhost)
API_GAME_URL=http://192.168.1.100:8000/api/v1
API_TRAINING_URL=http://192.168.1.100:8001/api/v1
```

### 2.2 Create Model Storage Directory

```bash
mkdir -p services/training/models
```

---

## Step 3: Run Services

### Option A: Run All Services with Docker Compose (Recommended)

```bash
# Start all services
docker-compose up

# Or run in detached mode
docker-compose up -d

# View logs
docker-compose logs -f

# Stop all services
docker-compose down
```

### Option B: Run Services Individually (Development)

Open 4 terminal windows:

**Terminal 1: Game API**
```bash
cd services/game-api
source venv/bin/activate
uvicorn src.main:app --reload --port 8000
```

**Terminal 2: Training Service**
```bash
cd services/training
source venv/bin/activate
uvicorn src.main:app --reload --port 8001
```

**Terminal 3: Web Frontend**
```bash
cd web
npm start
# Opens browser at http://localhost:3000
```

**Terminal 4: Mobile App (Optional)**
```bash
cd mobile

# Option 1: Android emulator
npm run android

# Option 2: Physical device (USB debugging enabled)
npm run android --device
```

---

## Step 4: Verify Installation

### 4.1 Check Service Health

```bash
# Game API health check
curl http://localhost:8000/api/v1/health

# Expected response:
# {"status":"healthy","timestamp":"2025-12-19T10:00:00Z","version":"1.0.0"}

# Training API health check
curl http://localhost:8001/api/v1/health

# Expected response:
# {"status":"healthy","gpu_available":true,"active_sessions":0,"timestamp":"2025-12-19T10:00:00Z"}
```

### 4.2 Create Test User

```bash
# Register a test user
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "username": "testuser",
    "password": "TestPass123!"
  }'

# Save the access_token from response for next steps
```

### 4.3 Create Test Game

```bash
# Create a game (replace YOUR_ACCESS_TOKEN with token from Step 4.2)
curl -X POST http://localhost:8000/api/v1/games \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "board_size": 19,
    "player_black": {
      "type": "human",
      "name": "Test User"
    },
    "player_white": {
      "type": "human",
      "name": "Player 2"
    },
    "title": "Test Game"
  }'

# Should return game object with game_id
```

### 4.4 Test Web Interface

Open browser to http://localhost:3000

**What you should see**:
- Login/Register page
- After login: Go game board interface
- Ability to create a new game
- Clickable board to place stones

**Test flow**:
1. Register a new account
2. Create a new game (19x19, human vs human)
3. Place a few stones on the board
4. Verify stones alternate black/white
5. Save the game
6. View game in history

### 4.5 Test Mobile App (If Running)

**Android Emulator/Device**:
1. App should launch with login screen
2. Login with test account
3. Navigate to "Play" tab
4. Create a game
5. Place stones by tapping intersections
6. Verify game is saved and syncs with web

---

## Step 5: Start AI Training (Optional)

Training takes hours/days depending on hardware. Start a small training run for testing:

```bash
# Start training session via API
curl -X POST http://localhost:8001/api/v1/training/sessions \
  -H "Content-Type: application/json" \
  -d '{
    "session_name": "Test Training Run",
    "config": {
      "board_size": 9,
      "num_residual_blocks": 5,
      "learning_rate": 0.001,
      "batch_size": 128,
      "snapshot_interval": 1000
    }
  }'

# Monitor training progress
curl http://localhost:8001/api/v1/training/sessions/SESSION_ID
```

**Expected Timeline (9x9 board, 5 blocks, CPU)**:
- First 1,000 games: ~2-4 hours
- First snapshot captured at 1,000 games
- AI will be weak initially, improving over time

**With GPU (NVIDIA GTX 1080 or better)**:
- First 1,000 games: ~30-60 minutes
- Much faster iteration

---

## Common Issues and Solutions

### Issue 1: MongoDB Connection Failed

**Symptom**: `MongoServerSelectionTimeoutError`

**Solution**:
```bash
# Check MongoDB is running
docker ps | grep mongodb

# Restart MongoDB
docker-compose restart mongodb

# Check MongoDB logs
docker logs <container_id>
```

### Issue 2: Port Already in Use

**Symptom**: `Address already in use` or `EADDRINUSE`

**Solution**:
```bash
# Find process using port 8000
lsof -i :8000  # On Linux/Mac
netstat -ano | findstr :8000  # On Windows

# Kill the process or change port in config
```

### Issue 3: Python Module Not Found

**Symptom**: `ModuleNotFoundError: No module named 'fastapi'`

**Solution**:
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue 4: React Build Errors

**Symptom**: `Module not found` or dependency errors

**Solution**:
```bash
# Delete node_modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Clear npm cache if issues persist
npm cache clean --force
npm install
```

### Issue 5: CUDA Out of Memory

**Symptom**: `RuntimeError: CUDA out of memory`

**Solution**:
```bash
# Reduce batch size in training config
# Edit services/training/.env:
INFERENCE_BATCH_SIZE=16  # Reduce from 32

# Or use smaller model
# In training request, reduce num_residual_blocks from 10 to 5
```

### Issue 6: Android App Can't Connect to API

**Symptom**: Network request failed, timeout

**Solution**:
```bash
# Use your machine's local IP, not localhost
# Find your IP:
ipconfig  # Windows
ifconfig  # Linux/Mac

# Update mobile/.env with your IP:
API_GAME_URL=http://192.168.1.100:8000/api/v1

# Rebuild and reinstall app
cd mobile
npm run android
```

---

## Development Workflow

### Running Tests

```bash
# Backend tests
cd services/game-api
pytest tests/

cd services/training
pytest tests/

# Frontend tests
cd web
npm test

cd mobile
npm test
```

### API Documentation

Once services are running:
- **Game API Docs**: http://localhost:8000/docs (Swagger UI)
- **Training API Docs**: http://localhost:8001/docs (Swagger UI)

### Database Management

```bash
# Access MongoDB shell
docker exec -it <mongodb_container> mongosh

# Use database
use gowizard

# List collections
show collections

# Query games
db.games.find().limit(5)

# Query users
db.users.find()
```

### Stopping Services

```bash
# If using Docker Compose
docker-compose down

# If running individually, press Ctrl+C in each terminal

# Stop and remove volumes (warning: deletes all data!)
docker-compose down -v
```

---

## Next Steps

### For Developers

1. **Review Architecture**: Read [plan.md](./plan.md) for system architecture
2. **Understand Data Model**: See [data-model.md](./data-model.md) for database schemas
3. **API Contracts**: Explore [contracts/](./contracts/) for OpenAPI specifications
4. **Implementation Tasks**: Check [tasks.md](./tasks.md) (generated via `/speckit.tasks` command)

### For AI Training

1. **Start Training**: Begin with 9x9 board to iterate faster
2. **Monitor Progress**: Watch training metrics in real-time
3. **Test Snapshots**: Play against AI at different training stages
4. **Visualize Weights**: Explore neural network evolution

### For Frontend Development

1. **Component Development**: Build Go board components first (P1)
2. **SGF Parser**: Implement SGF file upload and parsing (P2)
3. **Game Recording**: Add game save/replay functionality (P3)
4. **AI Integration**: Connect to training service for AI opponents (P4)
5. **Visualization**: Build training metrics dashboard (P5)
6. **Mobile Parity**: Port features to React Native (P6)

---

## Additional Resources

### Documentation
- FastAPI: https://fastapi.tiangolo.com
- PyTorch: https://pytorch.org/docs
- React: https://react.dev
- React Native: https://reactnative.dev
- MongoDB: https://docs.mongodb.com

### Go Game Resources
- SGF Format Spec: https://www.red-bean.com/sgf/
- Go Rules: https://senseis.xmp.net
- KataGo (inspiration): https://github.com/lightvector/KataGo

### Project Links
- GitHub Repository: [your-repo-url]
- Issue Tracker: [your-issues-url]
- API Documentation: http://localhost:8000/docs

---

## Support

If you encounter issues not covered in this guide:

1. Check the [Common Issues](#common-issues-and-solutions) section
2. Review service logs: `docker-compose logs [service_name]`
3. Open an issue on GitHub with:
   - Error message
   - Steps to reproduce
   - System info (OS, Python version, Node version)
   - Logs from affected service

---

**Happy Coding!** 🎮🤖

Start by implementing User Story 1 (Interactive Go Board) - it's the foundation for all other features.
