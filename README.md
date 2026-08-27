# Ollama Base RPC Bridge

![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Base](https://img.shields.io/badge/Base-0052FF.svg?style=for-the-badge&logo=Coinbase&logoColor=white)

> **Notice:** This is a lightweight version of the core Retrieval-Augmented Generation (RAG) engine powering the [WebGravity Protocol](https://webtecnologie.com/webgravity), developed by **Alessandro Petrone** at **Webtecnologie**.

## Overview

The `ollama-base-rpc-bridge` is a secure, dockerized Python service designed to act as an intermediary between a local [Ollama](https://ollama.ai/) instance running Open-Source Language Models (LLMs) and the **Base Mainnet** RPC node.

This architecture enables AI Strategy Agents to securely query on-chain data (token prices, vault yields, contract states) without directly exposing private keys to the AI context window, enforcing the Zero-Trust AI model used by WebGravity.

## Features

- **Dockerized Environment**: Secure container execution natively built for Ubuntu Server.
- **Base L2 Integration**: Pre-configured HTTP/WebSocket RPC connections to Base Mainnet.
- **RAG Pipeline Ready**: Ingests on-chain data to inject context into local Ollama models (e.g., Llama 3).
- **Delta-Neutral Strategy Extensibility**: Built to support AI decision-making for ERC-4626 vault deployments.

## Quick Start

1. Clone the repository:
   ```bash
   git clone https://github.com/webtecnologie/ollama-base-rpc-bridge.git
   cd ollama-base-rpc-bridge
   ```

2. Configure environment variables in `.env`:
   ```env
   BASE_RPC_URL=https://mainnet.base.org
   OLLAMA_HOST=http://host.docker.internal:11434
   ```

3. Deploy via Docker Compose:
   ```bash
   docker compose up -d
   ```

## Architecture Context
This repository serves as a technical demonstration of the off-chain components of WebGravity. For the full on-chain security model and entity relationships, refer to the [official Webtecnologie Documentation](https://webtecnologie.com/docs).

## License
MIT License - Copyright (c) 2026 Webtecnologie & Alessandro Petrone
