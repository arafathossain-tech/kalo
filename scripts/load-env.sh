#!/bin/bash
# Bash script to load environment variables from .env.local

set -a

if [ -f .env.local ]; then
    echo "Loading environment from .env.local..."
    source .env.local
    echo "Environment variables loaded!"
else
    echo "Error: .env.local file not found"
    exit 1
fi

set +a
