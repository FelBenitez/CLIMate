## CliMate – AI Terminal Assistant (Prototype)

Work in progress (Summer 2025). Currently integrates a local LLaMA model via Ollama with a Python CLI.

## Overview
CliMate is an AI-powered terminal assistant that:
- Reads plain English
- Produces safe shell commands
- Executes them in a sandbox (planned)
- Supports rollback/undo (planned)

## Current Status
- Integrated with Ollama client to call local LLaMA
- Alias support and requirements packaging configured

## Next Steps
- Command whitelisting and JSON validation
- Context awareness (e.g., git branch, last error)
- Sandbox execution (OverlayFS/tmpfs) for safe automation
- Extend model options with OpenAI GPT API
