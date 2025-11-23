#!/bin/bash
# Stop script for Medical Logistics Platform

cd "$(dirname "$0")"

if [ -f "server.pid" ]; then
    PID=$(cat server.pid)
    if ps -p $PID > /dev/null 2>&1; then
        kill $PID
        echo "✅ Server stopped (PID: $PID)"
        rm server.pid
    else
        echo "⚠️  Server process not found"
        rm server.pid
    fi
else
    # Try to find and kill any process on port 5000
    PID=$(lsof -ti:5000)
    if [ ! -z "$PID" ]; then
        kill $PID
        echo "✅ Server stopped (PID: $PID)"
    else
        echo "⚠️  No server running on port 5000"
    fi
fi

