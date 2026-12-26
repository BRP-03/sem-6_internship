# Sem-6 Internship — LLM Starter & Setup

This repository contains the initial setup and starter scripts for my Sem-6 internship tasks. It demonstrates setting up a Python virtual environment (`venv`), securely loading API keys from a `.env` file, and sending a prompt to the Gemini API to print the response (`task1/a1.py`).

## Project Structure

- `task1/a1.py` — Loads the API key from `.env`, sends a prompt to the Gemini API, and prints the reply.
- `task1/.env.example` — Template for required environment variables (the actual `.env` file is ignored).
- `.gitignore` — Excludes `venv/`, `.env`, and temporary files from Git tracking.

## Setup & Run

1. Create and activate the virtual environment in the project root:
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1

Output :
![Alt text](task1/task1-output.png)