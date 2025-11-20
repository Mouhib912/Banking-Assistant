#!/bin/bash

echo "Building Docker image..."
docker-compose build

echo "Creating .env file if not exists..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "Created .env file. Please edit it with your Brave API key."
fi

echo "Running setup (download PDFs and build index)..."
docker-compose run --rm banking-assistant python main.py setup

echo "Setup complete! Starting interactive mode..."
docker-compose run --rm banking-assistant python main.py
