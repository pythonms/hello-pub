# Contributing

Development in **hello-priv**; public releases mirrored to
[hello-pub](https://github.com/pythonms/hello-pub).

## Workflow

1. Branch from `dev`.
2. Conventional Commits: `feat:` / `fix:` / `feat!:`.
3. PR → `dev` (CI green).
4. Promote PR → squash to `main` (title = CHANGELOG).

Details: [docs/workflows/config-A-mirror-auto.md](docs/workflows/config-A-mirror-auto.md).

## Local checks

```sh
pip install -e ".[dev]"
ruff check .
coverage run -m unittest discover -s tests -v
```
