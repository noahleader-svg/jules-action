#!/bin/bash
set -e
echo "Building Docker image..."
docker build -t product-health-dashboard .

echo "Starting container on http://localhost:8000"
docker run -p 8000:8000 product-health-dashboard
