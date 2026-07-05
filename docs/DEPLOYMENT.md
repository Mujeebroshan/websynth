# Deployment Guide

WebSynth is designed for Kubernetes (K8s) deployment, but can also be run via Docker Compose.

## 1. Local Development (Docker Compose)
To run the entire suite locally including monitoring:
```bash
docker-compose -f docker-compose.yml -f infrastructure/monitoring/docker-compose.monitoring.yml up -d --build
```
Access the dashboard at `http://localhost:3000`.

## 2. Production (Kubernetes)
WebSynth provides manifest files for Kubernetes deployments.
1. Create your secrets (API Keys, DB Passwords):
   `kubectl create secret generic websynth-secrets --from-env-file=.env.production`
2. Apply the database stack (StatefulSet):
   `kubectl apply -f infrastructure/kubernetes/databases.yaml`
3. Deploy the core microservices:
   `kubectl apply -f infrastructure/kubernetes/`
4. Deploy the Nginx ingress or reverse proxy to expose the `frontend` and `gateway` services securely.

## 3. CI/CD
GitHub Actions are provided in `.github/workflows/` to automatically run tests, build Docker images, and push changes to the cluster on `main` branch pushes.
