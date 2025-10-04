# Docker Deployment

Containerized deployment for consistent, portable agent execution.

## Prerequisites
- Docker installed ([Get Docker](https://docs.docker.com/get-docker/))
- Docker Compose installed (included with Docker Desktop)

## Quick Start

### 1. Set Environment Variables
Create a `.env` file in the project root:
```bash
ANTHROPIC_API_KEY=your_key_here
```

### 2. Build and Run

#### CLI Deployment
```bash
docker-compose run --rm agent-cli
```

#### API Deployment
```bash
docker-compose up agent-api
```
API available at: `http://localhost:8000`

#### Streamlit Deployment
```bash
docker-compose up agent-streamlit
```
Web UI available at: `http://localhost:8501`

## Build Custom Image

```bash
# Build image
docker build -t my-agent -f deployment/docker/Dockerfile .

# Run container
docker run -it --env-file .env my-agent

# Run with custom command
docker run -it --env-file .env my-agent python deployment/cli/cli.py
```

## Production Deployment

### AWS ECS
```bash
# Push to ECR
aws ecr get-login-password | docker login --username AWS --password-stdin <account>.dkr.ecr.region.amazonaws.com
docker tag my-agent:latest <account>.dkr.ecr.region.amazonaws.com/my-agent:latest
docker push <account>.dkr.ecr.region.amazonaws.com/my-agent:latest

# Deploy to ECS (configure task definition)
```

### Google Cloud Run
```bash
# Build and push
gcloud builds submit --tag gcr.io/PROJECT_ID/my-agent

# Deploy
gcloud run deploy my-agent \
  --image gcr.io/PROJECT_ID/my-agent \
  --platform managed \
  --set-env-vars ANTHROPIC_API_KEY=your_key
```

### Azure Container Instances
```bash
# Build and push to ACR
az acr build --registry myregistry --image my-agent .

# Deploy
az container create \
  --resource-group myResourceGroup \
  --name my-agent \
  --image myregistry.azurecr.io/my-agent:latest \
  --environment-variables ANTHROPIC_API_KEY=your_key
```

## Features
- ✅ Multi-stage build for smaller images
- ✅ Production-ready configuration
- ✅ Volume mounts for data persistence
- ✅ Health checks configured
- ✅ Easy scaling

## Best For
- Cloud deployments (AWS, GCP, Azure)
- Kubernetes orchestration
- CI/CD pipelines
- Consistent environments
