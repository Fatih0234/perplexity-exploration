# Perplexity Sonar Exploration

Small Python sandbox for exploring Perplexity's Sonar models with the OpenAI
client configured against Perplexity's API.

## Setup

1. Create a `.env` file with `PERPLEXITY_API_KEY=...`.
2. Install dependencies with `uv sync`.
3. Run the script with `uv run python explore_sonar.py`.

## What the script does

- Basic online search query (model set in `basic_online_search`, change to
  `sonar-pro` if you want the online search model).
- Citation extraction from the raw response payload.
- Reasoning demo (currently `sonar-reasoning-pro`).
- Streaming token-by-token output (`sonar`).

## Why the OpenAI client works here

Perplexity exposes an OpenAI-compatible API. The script sets the client's
`base_url` to `https://api.perplexity.ai` so the standard OpenAI SDK methods
call Perplexity instead.
