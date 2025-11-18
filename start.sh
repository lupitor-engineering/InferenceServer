#!/bin/bash
# Start vLLM server in Docker

echo "Starting vLLM server..."
echo "This will download the model on first run (may take a few minutes)"
echo ""

docker-compose up -d

echo ""
echo "Server starting..."
echo "Check logs with: docker-compose logs -f"
echo ""
echo "Once ready, access at: http://YOUR_SERVER_IP:8000"
echo "API endpoint: http://YOUR_SERVER_IP:8000/v1/chat/completions"
echo ""
