# Access & Security

> All real secrets live in `.env` (git-ignored). Only `.env.example` is committed.
> Never paste API keys, passwords, or tokens into source files, configs, or docs.

## Local access

- Clone the repo, run `scripts/setup.ps1` (Windows) or `scripts/setup.sh` (Unix).
- Copy `.env.example` → `.env` and fill in values.

## API / provider access

- LLM / embedding keys (e.g. `OPENAI_API_KEY`) are read from `.env`.
- Use least-privilege keys scoped to this project where the provider supports it.
- Rotate keys if they are ever exposed; revoke the old key first.

## Vector database / data access

- The default vector store is a local Chroma directory under `vector_db/`.
- `data/`, `vector_db/`, `models/`, and `logs/` contents are git-ignored
  (only `.gitkeep` is tracked) so no project data leaks into version control.

## Docker access

- Container runs as non-root user `appuser` (uid 10001).
- No ports are exposed by default. Document and justify any port you add.
- Secrets are passed via `env_file: .env`, never baked into the image.

## Checklist

- [ ] `.env` is git-ignored and not committed
- [ ] `.env.example` is up to date with required keys
- [ ] No secrets in code, config, or docs
- [ ] Containers run as non-root
- [ ] Exposed ports documented
- [ ] No default/admin credentials in use
