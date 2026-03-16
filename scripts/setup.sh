#!/bin/bash

set -e

echo "Setting up Chain Quantilizer project..."

python3 -m pip install --upgrade pip

pip install -r requirements.txt

mkdir -p off-chain/data/raw
mkdir -p off-chain/data/processed
mkdir -p off-chain/data/synthetic
mkdir -p off-chain/models
mkdir -p off-chain/checkpoints/gan_uniswap_v4
mkdir -p off-chain/checkpoints/gan_uniswap_v4_test
mkdir -p off-chain/rl_trading/data
mkdir -p logs

if [ ! -f .env ]; then
    cp .env.example .env
    echo "Created .env file from .env.example. Please edit it with your configuration."
fi

echo "Setup complete!"
echo "Next steps:"
echo "1. Edit .env file with your API keys and configuration"
echo "2. Run 'make install-dev' for development mode"
echo "3. Start Foundry fork with 'make run-fork'"
echo "4. Run trading agent with 'make run-stateless' or 'make run-stateful'"
