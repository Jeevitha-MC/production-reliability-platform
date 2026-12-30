# Production-Ready Application Reliability Platform

A hands-on Site Reliability Engineering (SRE) project that simulates a production e-commerce application and builds monitoring, observability, and reliability practices around it.

## Project Overview

The goal is to build and operate a production-style application while practising real-world SRE concepts such as monitoring, incident detection, service reliability, performance testing, and troubleshooting.

## Technology Stack

- **Application:** Python, FastAPI
- **Containerization:** Docker
- **Monitoring:** Prometheus
- **Visualization:** Grafana
- **Logging:** Loki
- **Load Testing:** k6
- **Orchestration:** Kubernetes (Kind)
- **Automation:** Ansible

## Current Implementation

### Phase 1 – Application Deployment

- Created an e-commerce REST API using FastAPI.
- Built a Docker image.
- Deployed the application in a Docker container.
- Implemented health and readiness endpoints.
- Implemented product API.
- Added simulated HTTP 500 errors.
- Added simulated slow responses.
- Exposed application metrics using Prometheus Python Client.

### API Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Application home |
| `/health` | Health check |
| `/ready` | Readiness check |
| `/products` | Returns sample products |
| `/simulate-error` | Simulates HTTP 500 |
| `/simulate-slow` | Simulates a slow response |
| `/metrics` | Exposes Prometheus metrics |

## Run Locally

Build the Docker image:

```bash
docker build -t sre-ecommerce-api:v1 ./application
```

Run the container:

```bash
docker run -d --name ecommerce-api -p 8000:8000 sre-ecommerce-api:v1
```

Test the health endpoint:

```bash
curl http://localhost:8000/health
```

Access API documentation:

```text
http://localhost:8000/docs
```

Stop the container:

```bash
docker stop ecommerce-api
```

## Project Roadmap

- [x] Phase 1: FastAPI application and Docker deployment
- [ ] Phase 2: Prometheus and Grafana monitoring
- [ ] Phase 3: SLI, SLO and error budget implementation
- [ ] Phase 4: Alertmanager configuration
- [ ] Phase 5: Centralized logging using Loki
- [ ] Phase 6: Fault injection and incident management
- [ ] Phase 7: Load testing using k6
- [ ] Phase 8: Kubernetes deployment and Ansible automation
- [ ] Phase 9: Runbooks, incident reports and postmortems

## Learning Objectives

- Build and operate production-style applications.
- Understand monitoring and observability.
- Identify application performance issues.
- Implement reliability measurements and alerting.
- Practise incident response and root cause analysis.
- Develop practical SRE and infrastructure engineering skills.

**Project status:** In progress – Phase 1 completed.