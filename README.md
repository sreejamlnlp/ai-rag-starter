# RAG Project

A Python **AI / RAG** project scaffold: a document ingestion pipeline with
duplicate-processing prevention, a retrieval/query pipeline, typed config,
logging, tests, and Docker — set up with secure defaults.

## Project structure

```text
.
├── src/
│   ├── config.py            # typed settings from .env (pydantic-settings)
│   ├── logging_config.py    # console + rotating-file logging
│   ├── ingestion/
│   │   └── pipeline.py      # discover → dedup → chunk → upsert
│   ├── retrieval/
│   │   └── query.py         # search + answer
│   └── utils/
│       └── hashing.py       # content hashing for dedup
├── config/                  # non-secret YAML config (example committed)
├── data/                    # source documents (git-ignored)
├── vector_db/               # local vector store + manifest (git-ignored)
├── models/                  # local model artifacts (git-ignored)
├── logs/                    # runtime logs (git-ignored)
├── tests/                   # pytest suite
├── scripts/                 # setup.ps1 / setup.sh bootstrap
├── docs/                    # BRANCHING.md, ACCESS.md
├── Dockerfile, docker-compose.yml, .dockerignore
├── pyproject.toml, requirements.txt
└── .env.example
```

## Quick start (local)

```powershell
# Windows / PowerShell
./scripts/setup.ps1          # creates .venv, installs deps, copies .env
pytest                       # run the test suite

python -m src.ingestion.pipeline           # ingest docs from data/
python -m src.retrieval.query "your question"
```

```bash
# Linux / macOS
./scripts/setup.sh
pytest
python -m src.ingestion.pipeline
python -m src.retrieval.query "your question"
```

Put `.txt` / `.md` files into `data/` before running ingestion.

## Quick start (Docker)

```bash
docker compose up --build                   # runs ingestion (default CMD)
docker compose run --rm app python -m src.retrieval.query "your question"
```

Volumes persist `data/`, `vector_db/`, `models/`, and `logs/` across runs.
The container runs as a non-root user and has a healthcheck.

## Configuration

- Copy `.env.example` → `.env` and fill in values (e.g. `OPENAI_API_KEY`).
- Non-secret tuning lives in `config/config.example.yaml` → `config/config.yaml`.
- **Secrets never go in source, YAML, or git.** See [docs/ACCESS.md](docs/ACCESS.md).

## Wiring in a real RAG stack

The ingestion and retrieval modules run end-to-end as stubs. The two
integration points are clearly marked:

- `src/ingestion/pipeline.py` → `_upsert_to_vector_store()`
- `src/retrieval/query.py` → `search()` / `answer()`

Uncomment the optional deps in `requirements.txt` / `pyproject.toml` (`chromadb`,
`openai`, `tiktoken`) and fill those functions in.

## Contributing / branches

`feature/* → dev → master`. See [docs/BRANCHING.md](docs/BRANCHING.md).

## License

Licensed under the [Apache License 2.0](LICENSE). Copyright 2026 ai-rag-starter authors.
