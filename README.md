# Kubernetes CI/CD Deployment Platform

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.136-green?logo=fastapi)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?logo=kubernetes)
![GitHub Actions](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?logo=githubactions)

A cloud-native deployment platform demonstrating **containerization**, **Kubernetes orchestration**, and **CI/CD automation** using **FastAPI**, **Docker**, **Kubernetes**, and **GitHub Actions**.

The project showcases production-oriented deployment practices including rolling updates, health probes, resource management, and automated validation.

---

# Screenshots

## GitHub Actions CI Pipeline

![GitHub Actions](assets/github-actions.png)

## Kubernetes Deployment

![Kubernetes Cluster](assets/kubernetes-cluster.png)

---

# Overview

This project demonstrates how a containerized FastAPI application can be deployed to Kubernetes while following modern DevOps practices.

The platform includes:

* FastAPI REST API
* Docker containerization
* Kubernetes Deployments
* Kubernetes Services
* Health monitoring
* Rolling updates
* GitHub Actions CI pipeline

The objective is to demonstrate a complete cloud-native deployment workflow from source code to Kubernetes workloads.

---

# Deployment Architecture

```text
Developer
     │
     ▼
Git Push
     │
     ▼
GitHub Repository
     │
     ▼
GitHub Actions CI
     │
     ▼
Docker Image Build
     │
     ▼
Kubernetes Deployment
     │
     ▼
Replica Pods
     │
     ▼
Kubernetes Service
```

---

# Kubernetes Architecture

```text
                    Kubernetes Cluster

                 ┌──────────────────────┐
                 │      Deployment      │
                 └──────────┬───────────┘
                            │
              ┌─────────────┴─────────────┐
              │                           │
        FastAPI Pod                FastAPI Pod
              │                           │
              └─────────────┬─────────────┘
                            │
                    Kubernetes Service
                            │
                            ▼
                         Clients
```

---

# Features

* FastAPI REST API
* Docker containerization
* Kubernetes Deployment
* Multi-replica architecture
* Kubernetes Service exposure
* Rolling Update strategy
* Readiness Probe
* Liveness Probe
* Resource Requests & Limits
* Health endpoint (`/health`)
* Production-oriented Dockerfile
* GitHub Actions CI pipeline
* Docker image validation
* Kubernetes manifest validation

---

# Technology Stack

## Backend

* Python
* FastAPI
* Uvicorn

## Containerization

* Docker

## Orchestration

* Kubernetes
* Deployments
* Pods
* Services

## CI/CD

* GitHub Actions

---

# Project Structure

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
├── assets/
│   ├── github-actions.png
│   └── kubernetes-cluster.png
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── Dockerfile
├── requirements.txt
└── README.md
```

---

# Quick Start

## Clone Repository

```bash
git clone https://github.com/h2-erdogan/k8s-cicd-deployment-platform.git

cd k8s-cicd-deployment-platform
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Locally

```bash
uvicorn app.main:app --reload
```

Application:

```text
http://localhost:8000
```

Swagger UI:

```text
http://localhost:8000/docs
```

---

# Docker

## Build Image

```bash
docker build -t k8s-cicd-platform .
```

## Run Container

```bash
docker run -p 8002:8000 k8s-cicd-platform
```

Application:

```text
http://localhost:8002
```

---

# Kubernetes Deployment

Deploy resources:

```bash
kubectl apply -f k8s/
```

Verify resources:

```bash
kubectl get deployments
kubectl get pods
kubectl get services
```
---

# API Endpoints

| Method | Endpoint  | Description             |
| ------ | --------- | ----------------------- |
| GET    | `/`       | Application information |
| GET    | `/health` | Health check endpoint   |

---

## Example Response

### GET /

```json
{
  "message": "Kubernetes CI/CD Deployment Platform"
}
```

### GET /health

```json
{
  "status": "healthy"
}
```

---

# Health Monitoring

The application exposes a dedicated health endpoint used by Kubernetes probes.

```http
GET /health
```

This endpoint enables:

* Kubernetes Readiness Probes
* Kubernetes Liveness Probes
* External monitoring systems
* Container health validation

---

# Kubernetes Deployment Features

The deployment manifest includes several production-oriented Kubernetes features.

## Readiness Probe

The readiness probe verifies when the application is ready to receive traffic.

```text
Endpoint:
/health
```

Benefits:

* Prevents traffic before application startup
* Improves deployment reliability
* Supports rolling updates

---

## Liveness Probe

The liveness probe continuously checks application health.

Benefits:

* Automatic pod recovery
* Improved availability
* Self-healing workloads

---

## Resource Management

The deployment defines CPU and memory requests and limits.

```text
Requests
CPU:    100m
Memory: 128Mi

Limits
CPU:    500m
Memory: 256Mi
```

Benefits:

* Predictable scheduling
* Better cluster utilization
* Resource isolation

---

## Rolling Update Strategy

The Deployment uses Kubernetes Rolling Updates.

Benefits:

* Zero-downtime deployments
* Controlled rollout
* High availability

---

# Kubernetes Resources

| Resource        | Purpose                      |
| --------------- | ---------------------------- |
| Deployment      | Manages application replicas |
| Pods            | Run FastAPI containers       |
| Service         | Exposes application          |
| Readiness Probe | Traffic validation           |
| Liveness Probe  | Health monitoring            |

---

# CI/CD Pipeline

GitHub Actions automatically performs:

* Repository checkout
* Python environment setup
* Dependency installation
* Python syntax validation
* Docker image build
* Kubernetes manifest validation

The workflow runs automatically on:

* Push events
* Pull requests

Workflow file:

```text
.github/workflows/ci.yml
```

---

# Design Decisions

The project follows several production-oriented DevOps practices.

## Containerization

* Lightweight Python image
* Non-root container user
* Dockerized FastAPI application

## Kubernetes

* Multi-replica deployment
* Rolling updates
* Readiness probes
* Liveness probes
* Resource requests and limits

## CI/CD

* Automated validation
* Docker image build
* Kubernetes manifest validation

## Backend

* FastAPI REST API
* Health endpoint
* Lightweight application design

---

# Key Highlights

* Cloud-native deployment architecture
* Kubernetes orchestration
* Docker containerization
* Multi-replica deployment
* Health monitoring
* Rolling update strategy
* Resource management
* CI automation with GitHub Actions
* Production-oriented Kubernetes configuration

---

# Future Improvements

## Cloud

* Azure Kubernetes Service (AKS)
* Amazon Elastic Kubernetes Service (EKS)
* Google Kubernetes Engine (GKE)

## Infrastructure as Code

* Terraform
* Helm Charts

## Security

* Kubernetes Secrets
* RBAC
* Network Policies
* Container image scanning

## Monitoring

* Prometheus
* Grafana
* Alertmanager

## GitOps

* Argo CD
* Flux CD

---

# Author

**Hasibe Erdogan**

GitHub:

https://github.com/h2-erdogan
