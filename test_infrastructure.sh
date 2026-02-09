#!/bin/bash

echo "=== Hospital Asset Maintenance Infrastructure Test ==="

# 1. Check if docker is installed
if ! command -v docker &> /dev/null
then
    echo "Error: docker could not be found. Please run this in WSL (Debian) with Docker installed."
    exit 1
fi

# 2. Check for .env file
if [ ! -f .env ]; then
    echo "Warning: .env file not found. Copying from .env.example..."
    cp .env.example .env
fi

# 3. Start services
echo "Starting services..."
docker compose up -d --build

# 4. Check container status
echo "Checking containers..."
sleep 30
docker compose ps

# 5. Check Odoo connectivity
echo "Checking Odoo connectivity on http://localhost:8069..."
curl -s -I http://localhost:8069 | grep HTTP

# 6. Check Line Gateway connectivity
echo "Checking Line Gateway connectivity on http://localhost:5000/callback..."
curl -s -I -X POST http://localhost:5000/callback -H "X-Line-Signature: fake-signature" | grep HTTP

echo "=== Test Suite Completed ==="