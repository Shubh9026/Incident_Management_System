# Infrastructure / SRE Intern Assignment: Incident Management System

**GitHub Repository:** [https://github.com/Shubh9026/Incident_Management_System](https://github.com/Shubh9026/Incident_Management_System)

This project is a full-stack Incident Management System built as part of the Infrastructure / SRE Intern Assignment. It provides a FastAPI backend to ingest and manage signals, and a React frontend to visualize and manage incidents in real-time.

## Features & Non-Functional Items Implemented

### 1. Performance & Real-time Communication
- **WebSocket Integration:** The backend uses WebSockets to push updates (`NEW_SIGNAL`, `INCIDENT_CLOSED`) to the frontend in real-time, eliminating the need for inefficient long-polling.
- **Asynchronous Endpoints:** Core endpoints utilize `async def` in FastAPI to handle high concurrency effectively.
- **Debouncing Logic:** implemented `should_create_new_incident` to intelligently group related signals into single incidents rather than overwhelming the database with redundant incident creation.

### 2. Security Layers
- **CORS Configuration:** Explicitly implemented `CORSMiddleware` in FastAPI to manage Cross-Origin Resource Sharing.
- **Dependency Injection for DB:** Uses FastAPI's `Depends(get_db)` for database session management to prevent SQL injection and ensure safe connection lifecycle management.

### 3. Containerization & Packaging
- **Dockerized Architecture:** Both the frontend (React + NGINX) and backend (FastAPI) are fully containerized using Docker.
- **Microservices Setup:** The system runs with isolated services for PostgreSQL, MongoDB, Redis, Backend, and Frontend.

---

## Getting Started

### Prerequisites
- Docker
- Docker Compose

### Running the Application

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd Project_for_Health_check_of_api
   ```

2. **Start the containers:**
   ```bash
   docker-compose up --build -d
   ```

3. **Access the Application:**
   - **Frontend UI:** [http://localhost:3000](http://localhost:3000)
   - **Backend API:** [http://localhost:8000](http://localhost:8000)
   - **Swagger Documentation:** [http://localhost:8000/docs](http://localhost:8000/docs)

### Stopping the Application
```bash
docker-compose down
```

## Technologies Used
- **Backend:** FastAPI, SQLAlchemy, WebSockets
- **Databases:** PostgreSQL, MongoDB, Redis
- **Frontend:** React, Axios
- **DevOps:** Docker, Docker Compose, Nginx
