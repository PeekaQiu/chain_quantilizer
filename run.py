#!/usr/bin/env python3
"""
Chain Quantilizer - Web3 AI Trading Agent
Main entry point for running the trading system
"""

import os
import sys
import argparse
import subprocess
from pathlib import Path

def setup_environment():
    """Setup project environment"""
    project_root = Path(__file__).parent.absolute()
    os.chdir(project_root)
    sys.path.insert(0, str(project_root))
    sys.path.insert(0, str(project_root / "on-chain"))
    sys.path.insert(0, str(project_root / "off-chain"))

def run_stateless_agent(args):
    """Run the stateless trading agent"""
    os.environ["TARGET_ALLOCATION"] = str(args.target_allocation)
    cmd = [sys.executable, "on-chain/uniswap_v4_stateless_trading_agent.py"]
    if args.iterations:
        cmd.extend(["--iterations", str(args.iterations)])
    if args.target_allocation != 0.5:
        cmd.extend(["--target-allocation", str(args.target_allocation)])
    subprocess.run(cmd)

def run_stateful_agent(args):
    """Run the stateful trading agent"""
    cmd = [sys.executable, "on-chain/uniswap_v4_stateful_trading_agent.py"]
    if args.iterations:
        cmd.extend(["--iterations", str(args.iterations)])
    if args.target_allocation != 0.5:
        cmd.extend(["--target-allocation", str(args.target_allocation)])
    if args.test_mode:
        cmd.append("--test-mode")
    if args.observe:
        cmd.extend(["--observe", str(args.observe)])
    if args.observe_time:
        cmd.extend(["--observe-time", str(args.observe_time)])
    if args.observe_cycles:
        cmd.extend(["--observe-cycles", str(args.observe_cycles)])
    subprocess.run(cmd)

def run_data_collection(args):
    """Run data collection"""
    subprocess.run([sys.executable, "on-chain/collect_raw_data.py"])

def run_process_data(args):
    """Run data processing"""
    subprocess.run([sys.executable, "off-chain/process_raw_data.py"])

def run_train_gan(args):
    """Train GAN model"""
    cmd = [sys.executable, "off-chain/generate_synthetic_data.py", "train"]
    if args.quick_test:
        cmd.append("--quick-test")
    subprocess.run(cmd)

def run_generate_data(args):
    """Generate synthetic data"""
    cmd = [
        sys.executable, "off-chain/generate_synthetic_data.py", "generate",
        "--num-sequences", str(args.num_sequences)
    ]
    subprocess.run(cmd)

def run_train_rl(args):
    """Train RL model"""
    cmd = [
        sys.executable, "off-chain/rl_trading/train_dqn.py",
        "--timesteps", str(args.timesteps)
    ]
    subprocess.run(cmd)

def run_swap_test(args):
    """Run basic swap test"""
    if args.direction == "eth_to_usdc":
        subprocess.run([sys.executable, "on-chain/eth_to_usdc_swap.py"])
    else:
        subprocess.run([sys.executable, "on-chain/usdc_to_eth_swap.py"])

def main():
    setup_environment()

    parser = argparse.ArgumentParser(
        description="Chain Quantilizer - Web3 AI Trading Agent",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run stateless agent
  python run.py stateless --iterations 10

  # Run stateful agent with observation mode
  python run.py stateful --observe-cycles 5 --iterations 10

  # Collect and process data
  python run.py collect-data
  python run.py process-data

  # Train GAN and generate synthetic data
  python run.py train-gan --quick-test
  python run.py generate-data --num-sequences 1000

  # Train RL model
  python run.py train-rl --timesteps 100000

  # Run swap test
  python run.py swap-test --direction eth_to_usdc
        """
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # Stateless agent
    stateless_parser = subparsers.add_parser("stateless", help="Run stateless trading agent")
    stateless_parser.add_argument("--target-allocation", type=float, default=0.5)
    stateless_parser.add_argument("--iterations", type=int, default=None)
    stateless_parser.set_defaults(func=run_stateless_agent)

    # Stateful agent
    stateful_parser = subparsers.add_parser("stateful", help="Run stateful trading agent")
    stateful_parser.add_argument("--target-allocation", type=float, default=0.5)
    stateful_parser.add_argument("--iterations", type=int, default=None)
    stateful_parser.add_argument("--test-mode", action="store_true")
    stateful_parser.add_argument("--observe", type=int, default=None)
    stateful_parser.add_argument("--observe-time", type=int, default=None)
    stateful_parser.add_argument("--observe-cycles", type=int, default=None)
    stateful_parser.set_defaults(func=run_stateful_agent)

    # Data collection
    collect_parser = subparsers.add_parser("collect-data", help="Collect raw blockchain data")
    collect_parser.set_defaults(func=run_data_collection)

    # Data processing
    process_parser = subparsers.add_parser("process-data", help="Process raw data")
    process_parser.set_defaults(func=run_process_data)

    # GAN training
    gan_parser = subparsers.add_parser("train-gan", help="Train GAN model")
    gan_parser.add_argument("--quick-test", action="store_true")
    gan_parser.set_defaults(func=run_train_gan)

    # Data generation
    generate_parser = subparsers.add_parser("generate-data", help="Generate synthetic data")
    generate_parser.add_argument("--num-sequences", type=int, default=1000)
    generate_parser.set_defaults(func=run_generate_data)

    # RL training
    rl_parser = subparsers.add_parser("train-rl", help="Train RL model")
    rl_parser.add_argument("--timesteps", type=int, default=100000)
    rl_parser.set_defaults(func=run_train_rl)

    # Swap test
    swap_parser = subparsers.add_parser("swap-test", help="Run basic swap test")
    swap_parser.add_argument("--direction", choices=["eth_to_usdc", "usdc_to_eth"], default="eth_to_usdc")
    swap_parser.set_defaults(func=run_swap_test)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    args.func(args)

if __name__ == "__main__":
    main()
