import os
from pathlib import Path

try:
    from dotenv import load_dotenv
    env_path = Path(__file__).parent / ".env"
    if env_path.exists():
        load_dotenv(dotenv_path=env_path)
except ImportError:
    pass

BASE_RPC_URLS = os.environ.get("BASE_RPC_URLS", "https://mainnet.base.org").split(",")
BASE_RPC_URL = BASE_RPC_URLS[0]
LOCAL_RPC_URL = os.environ.get("LOCAL_RPC_URL", "http://localhost:8545")

PRIVATE_KEY = os.environ.get("PRIVATE_KEY", "")
OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "")

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")
TRADING_MODEL = os.environ.get("TRADING_MODEL", "qwen2.5:3b")

USE_FORK = os.environ.get("USE_FORK", "true").lower() == "true"
TRADE_INTERVAL = int(os.environ.get("TRADE_INTERVAL", "10"))
DEFAULT_ETH_ALLOCATION = float(os.environ.get("DEFAULT_ETH_ALLOCATION", "0.5"))
MODEL_KEY = os.environ.get("MODEL_KEY", "qwen3b")

USE_MLX_MODEL = os.environ.get("USE_MLX_MODEL", "false").lower() == "true"
MLX_BASE_MODEL = os.environ.get("MLX_BASE_MODEL", "Qwen/Qwen2.5-3B")
MLX_ADAPTER_PATH = os.environ.get(
    "MLX_ADAPTER_PATH",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "off-chain", "models", "trading_model_lora")
)
MLX_TEMPERATURE = 0.0

UNISWAP_V4_POOL_MANAGER = "0x498581fF718922c3f8e6A244956aF099B2652b2b"
UNISWAP_V4_POSITION_DESCRIPTOR = "0x25D093633990DC94BeDEeD76C8F3CDaa75f3E7D5"
UNISWAP_V4_POSITION_MANAGER = "0x7C5f5A4bBd8fD63184577525326123B519429bDc"
UNISWAP_V4_QUOTER = "0x0d5e0F971ED27FBfF6c2837bf31316121532048D"
UNISWAP_V4_STATE_VIEW = "0xA3c0c9b65baD0b08107Aa264b0f3dB444b867A71"
UNISWAP_V4_UNIVERSAL_ROUTER = "0x6ff5693b99212da76ad316178a184ab56d299b43"
UNISWAP_V4_ETH_USDC_POOL = "0x96d4b53a38337a5733179751781178a2613306063c511b78cd02684739288c0a"

BASE_USDC_ADDRESS = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
ETH_ADDRESS = "0x0000000000000000000000000000000000000000"
WETH_ADDRESS = "0x4200000000000000000000000000000000000006"

BASE_BLOCK_TIME = 2
START_BLOCK = 25350999
BATCH_SIZE = 200

OLLAMA_MODEL = TRADING_MODEL

AVAILABLE_MODELS = {
    'qwen3b': {
        'model': 'qwen2.5:3b',
        'context_capacity': 32768,
        'provider': 'ollama'
    },
    'qwen-trader': {
        'model': 'trader-qwen:latest',
        'context_capacity': 32768,
        'provider': 'ollama'
    },
    'fin-r1': {
        'model': 'hf.co/Mungert/Fin-R1-GGUF',
        'context_capacity': 32768,
        'provider': 'ollama'
    },
    'grok4': {
        'model': 'x-ai/grok-4',
        'context_capacity': 256000,
        'provider': 'openrouter'
    },
    'kimi-k2': {
        'model': 'moonshotai/kimi-k2:free',
        'context_capacity': 65536,
        'provider': 'openrouter'
    },
}

MIN_STRATEGY_DURATION = 30 * 60
MAX_STRATEGY_DURATION = 24 * 60 * 60
REBALANCE_THRESHOLD = 0.5

CONTEXT_WARNING_THRESHOLD = 0.9
SUMMARIZATION_COOLDOWN = 2 * 60

def get_context_capacity(model_key=MODEL_KEY, test_mode=False):
    if test_mode:
        return 2000
    model_info = AVAILABLE_MODELS.get(model_key.lower())
    if not model_info:
        raise ValueError(f"Invalid model key: {model_key}")
    return int(model_info['context_capacity'])

GAN_CONFIG = {
    'sequence_length': 24,
    'condition_window': 20,
    'batch_size': 32,
    'latent_dim': 48,
    'hidden_dim': 256,
    'num_heads': 8,
    'num_layers': 4,
    'dropout': 0.1,
    'epochs': 150,
    'learning_rate': 0.0002,
    'n_critic': 5,
    'lambda_gp': 10.0,
    'early_stopping_patience': 30,
    'seed': 42,
    'output_dir': 'off-chain/models/gan_uniswap_v4',
    'checkpoint_dir': 'off-chain/checkpoints/gan_uniswap_v4',
    'processed_data_path': 'off-chain/data/processed/processed_swaps.csv',
    'synthetic_data_dir': 'off-chain/data/synthetic'
}

QUICK_TEST_GAN_CONFIG = {
    'sequence_length': 24,
    'condition_window': 20,
    'batch_size': 64,
    'latent_dim': 16,
    'hidden_dim': 64,
    'num_heads': 8,
    'num_layers': 2,
    'dropout': 0.1,
    'epochs': 20,
    'learning_rate': 0.0002,
    'n_critic': 3,
    'lambda_gp': 10.0,
    'early_stopping_patience': 5,
    'seed': 42,
    'output_dir': 'off-chain/models/gan_uniswap_v4_test',
    'checkpoint_dir': 'off-chain/checkpoints/gan_uniswap_v4_test',
    'processed_data_path': 'off-chain/data/processed/processed_swaps.csv',
    'synthetic_data_dir': 'off-chain/data/synthetic_test'
}

QUICK_TEST_MODE = os.environ.get("QUICK_TEST_MODE", "false").lower() == "true"
