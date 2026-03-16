from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="chain-quantilizer",
    version="0.1.0",
    author="Trading Agent Team",
    description="Web3 AI Trading Agent with GAN, LoRA and RL",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.10",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "chain-quantilizer-stateless=on-chain.uniswap_v4_stateless_trading_agent:main",
            "chain-quantilizer-stateful=on-chain.uniswap_v4_stateful_trading_agent:main",
        ],
    },
)
