# FastAPI Deployment

Production-ready REST API for the agent.

## Installation

```bash
# Install dependencies
uv add fastapi uvicorn

# Or with pip
pip install fastapi uvicorn
```

## Usage

### Local Development
```bash
# Run with auto-reload
uvicorn deployment.fastapi.api:app --reload

# Or directly
python deployment/fastapi/api.py
```

API will be available at `http://localhost:8000`

### API Documentation
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Endpoints

### POST /query
Send a query to the agent
```bash
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "What is AI?",
    "output_style": "concise"
  }'
```

### POST /query/simple
Simplified query endpoint
```bash
curl -X POST "http://localhost:8000/query/simple" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Hello!"}'
```

### GET /styles
List available output styles
```bash
curl "http://localhost:8000/styles"
```

### GET /
Health check
```bash
curl "http://localhost:8000"
```

## Production Deployment

### Deploy to Railway
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up
```

### Deploy to Fly.io
```bash
# Install Fly CLI
curl -L https://fly.io/install.sh | sh

# Launch app
fly launch
fly deploy
```

### Deploy to Render
1. Connect your GitHub repository
2. Select "Web Service"
3. Build command: `uv sync`
4. Start command: `uvicorn deployment.fastapi.api:app --host 0.0.0.0 --port $PORT`

### Environment Variables
Set these in your deployment platform:
```
ANTHROPIC_API_KEY=your_key_here
```

## Features
- ✅ RESTful API endpoints
- ✅ Automatic API documentation
- ✅ CORS support
- ✅ Request/response validation
- ✅ Error handling
- ✅ Health check endpoint

## Best For
- Production applications
- Mobile app backends
- Third-party integrations
- Microservices architecture
