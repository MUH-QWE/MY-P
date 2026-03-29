#!/bin/bash

# Security Scanner - Linux/macOS Launcher
echo "======================================================================"
echo "    Comprehensive Security Scanner - Web Dashboard (Linux/macOS)"
echo "======================================================================"

# Check for Node.js
if ! command -v node &> /dev/null
then
    echo "[ERROR] Node.js is not installed. Please install it first (https://nodejs.org/)"
    exit 1
fi

# Go to script directory
cd "$(dirname "$0")"

# Free up port 3000 if occupied (Linux/macOS style)
PORT=3000
PID=$(lsof -t -i:$PORT)
if [ ! -z "$PID" ]; then
    echo "[INFO] Port $PORT is busy. Freeing it..."
    kill -9 $PID
fi

# Run portable setup
echo "[INFO] Starting Setup..."
node portable-setup.mjs

# Open browser if possible
if command -v xdg-open &> /dev/null; then
  xdg-open http://localhost:3000
elif command -v open &> /dev/null; then
  open http://localhost:3000
fi
