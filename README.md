# Kubernetes CI/CD Deployment Platform

A cloud-native deployment platform demonstrating containerization, Kubernetes orchestration, and CI/CD automation using FastAPI, Docker, Kubernetes, and GitHub Actions.

---

## Screenshots

### GitHub Actions CI Pipeline

![GitHub Actions](assets/github-actions.png)

### Kubernetes Deployment

![Kubernetes Cluster](assets/kubernetes-cluster.png)

---

## Features

- FastAPI Application
- Docker Containerization
- Kubernetes Deployment
- Multi-Replica Pod Architecture
- Kubernetes Service Exposure
- GitHub Actions CI/CD Pipeline
- Automated Docker Image Build
- Kubernetes Manifest Validation
- Scalable Infrastructure Design

---

## Tech Stack

### Backend

- Python
- FastAPI
- Uvicorn

### Containerization

- Docker

### Orchestration

- Kubernetes
- Deployments
- Pods
- Services

### CI/CD

- GitHub Actions

---

## Architecture

```text
Developer Push
      │
      ▼
GitHub Repository
      │
      ▼
GitHub Actions CI Pipeline
      │
      ▼
Docker Image Build
      │
      ▼
Kubernetes Deployment
      │
      ▼
Pods (Replicas)
      │
      ▼
Kubernetes Service
```

---

## Project Structure

```text
k8s-cicd-deployment-platform/
│
├── app/
│   └── main.py
│
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── assets/
│   ├── github-actions.png
│   └── kubernetes-cluster.png
│
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## API Endpoint

### Root Endpoint

```http
GET /
```

### Response

```json
{
  "message": "Kubernetes CI/CD Deployment Platform"
}
```

---

## Local Development

### Clone Repository

```bash
git clone https://github.com/h2-erdogan/k8s-cicd-deployment-platform.git
cd k8s-cicd-deployment-platform
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
uvicorn app.main:app --reload
```

Application URL:

```text
http://localhost:8000
```

---

## Docker

### Build Image

```bash
docker build -t k8s-cicd-platform .
```

### Run Container

```bash
docker run -p 8002:8000 k8s-cicd-platform
```

Application URL:

```text
http://localhost:8002
```

---

## Kubernetes Deployment

### Apply Resources

```bash
kubectl apply -f k8s/
```

### Verify Deployment

```bash
kubectl get deployments
```

```bash
kubectl get pods
```

```bash
kubectl get services
```

Expected Output:

```text
NAME           READY   UP-TO-DATE   AVAILABLE
k8s-cicd-app   2/2     2            2
```

---

## Scaling

Scale application replicas:

```bash
kubectl scale deployment k8s-cicd-app --replicas=4
```

Verify:

```bash
kubectl get pods
```

---

## CI/CD Pipeline

The GitHub Actions workflow automatically performs:

- Repository Checkout
- Python Environment Setup
- Dependency Installation
- Docker Image Build
- Kubernetes Manifest Validation

Pipeline executes automatically on:

- Push Events
- Pull Requests

Workflow File:

```text
.github/workflows/ci.yml
```

---

## Kubernetes Resources

### Deployment

- 2 Replica Pods
- FastAPI Container
- Container Port 8000

### Service

- NodePort Service
- Internal Cluster Networking
- External Access Support

---

## Achievements

- Containerized FastAPI application using Docker
- Deployed workloads to Kubernetes
- Implemented multi-replica deployment architecture
- Configured Kubernetes Services and Deployments
- Automated build validation with GitHub Actions
- Established a CI/CD workflow for deployment validation
- Demonstrated cloud-native application deployment practices

---

## Future Improvements

### Cloud Deployment

- Azure Kubernetes Service (AKS)
- Azure Container Registry (ACR)
- Azure DevOps Integration

### Infrastructure as Code

- Terraform
- Helm Charts

### Monitoring

- Prometheus
- Grafana

### Security

- Kubernetes Secrets
- RBAC Configuration
- Container Image Scanning

---

## Author

**Hasibe Erdogan**

