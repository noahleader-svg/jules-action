# Product Health Dashboard

A data-driven executive dashboard for tracking product launch success, adoption, and value.

## Features

- **Executive Scorecard:** High-level view of P0 and standard launches.
- **Metrics:** Track Uplift, Revenue, Churn, Contact Rate, and more.
- **Mock Data:** Simulates integration with Finance, Sales Ops, and Prism.
- **Role-Based Views:** Toggle between Executive, Sales VP, and Product Manager perspectives.

## Tech Stack

- **Frontend:** React, Vite, Tailwind CSS 4
- **Backend:** Python, FastAPI, Pydantic
- **Deployment:** Docker

## Quick Start

### Using Docker (Recommended)

Run the included script to build and start the dashboard:

```bash
./run.sh
```

Access the dashboard at `http://localhost:8000`.

### Local Development

1. **Backend:**
   ```bash
   cd backend
   pip install -r requirements.txt
   uvicorn main:app --reload
   ```

2. **Frontend:**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

   Note: The frontend is configured to proxy API requests to `http://localhost:8000`.

## Architecture

- `backend/`: FastAPI application serving the API and static frontend files.
- `frontend/`: React application built with Vite.
- `Dockerfile`: Multi-stage build for production-ready container.
