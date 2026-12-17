# Task Manager API — Local Linux Deployment (Docker + Nginx + WSL2)

A production-style deployment of a Python/Flask Task Manager REST API on a **local Linux server simulation** using WSL2, Docker, Docker Compose, and Nginx as a reverse proxy.

> **Note:** This is a **local infrastructure simulation** — no AWS, no cloud account, no paid services. It simulates a real server deployment workflow on a personal Windows PC using WSL2.

---

## 🎯 Objective

Deploy an existing Task Manager REST API on a Linux environment using:

- **WSL2 + Ubuntu** as the Linux server
- **Docker** for containerization
- **Docker Compose** for orchestration
- **Nginx** as a reverse proxy
- **Docker named volume** for persistent SQLite storage
- **Docker bridge network** for internal container communication

Only Nginx exposes port `80` to the host. The Flask API is reachable only inside the Docker network (port `5000`, not published to the host).

---

## 🏗️ Architecture

```mermaid
flowchart LR
    Browser["Windows Browser<br/>http://localhost"]
    subgraph WSL2["WSL2 — Ubuntu"]
        subgraph Docker["Docker Engine"]
            subgraph Net["app-network (bridge 172.18.0.0/16)"]
                Nginx["nginx-proxy<br/>:80<br/>172.18.0.3"]
                API["task-manager-api<br/>Flask :5000<br/>172.18.0.2"]
            end
            Vol[("sqlite_data<br/>named volume")]
        end
    end

    Browser -->|HTTP :80| Nginx
    Nginx -->|proxy_pass http://api:5000| API
    API -->|SQLite /app/instance/tasks.db| Vol
