# Branching Strategy

## Branches

| Branch     | Purpose                                  |
|------------|------------------------------------------|
| `master`   | Stable, production-ready code only.      |
| `dev`      | Active development / integration branch. |
| `feature/*`| Individual features and fixes.           |

## Flow

```text
feature/* → dev → master
```

1. Branch off `dev`: `git checkout dev && git checkout -b feature/my-thing`
2. Commit work in the feature branch.
3. Open a PR into `dev`. Merge after review + green CI.
4. Periodically promote `dev` → `master` for releases.

## Commit message guidelines

Use [Conventional Commits](https://www.conventionalcommits.org/):

```text
<type>(optional scope): <short summary>

feat:     a new feature
fix:      a bug fix
docs:     documentation only
refactor: code change that neither fixes a bug nor adds a feature
test:     adding or fixing tests
chore:    tooling, deps, build
```

Example: `feat(ingestion): add duplicate-prevention manifest`
