"""The settings of the optional `--live` runs: Ollama's address on your own computer and the course's pinned models.

The tests and the plain runs (`python main.py`) never use these. `course/package.json` names the same model in
`config.embeddingModel`, for `npm run local-model` and `npm run help`; a repository test checks that the two agree.
"""

import os

# Ollama's address on your own computer. Nothing leaves the machine.
OLLAMA_URL = "http://127.0.0.1:11434"

# The course's free embedding model, pinned by its Ollama tag: all-minilm, the 22-million-parameter version
# (46 MB to download). COURSE_EMBEDDING_MODEL picks another one, such as "nomic-embed-text", if you have it.
PINNED_EMBEDDING_MODEL = "all-minilm:22m"
EMBEDDING_MODEL = os.environ.get("COURSE_EMBEDDING_MODEL", "").strip() or PINNED_EMBEDDING_MODEL

# How long to wait for Ollama to answer one request, in seconds. A small model on a laptop answers in a few.
TIMEOUT_SECONDS = 60
