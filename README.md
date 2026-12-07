# hello-priv

Ćwiczeniowa aplikacja **FastAPI** z procesem priv → pub (model A).

Publiczne lustro: [hello-pub](https://github.com/pythonms/hello-pub).

## Uruchomienie lokalne

```sh
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
python -m hello_app
# http://localhost:8000/docs
```

Albo: `docker compose up --build`

| Endpoint | Opis |
|----------|------|
| `GET /` | powitanie |
| `GET /health` | liveness |
| `GET /version` | wersja z `__version__.py` |

## Proces wydania

1. Praca na `dev` → PR → squash.
2. Actions bumpuje `X.Y.Z.devN` (tag tylko na origin).
3. Promote PR `dev` → `main` → squash (tytuł = CHANGELOG).
4. Main Release: czyste `vX.Y.Z` + sync do `hello-pub`.

Na priv **default branch = `dev`** (pub zostaje na `main`) — [SETUP.md](SETUP.md) §4.

Start ćwiczenia: **[PRACTICE.md](PRACTICE.md)** · szczegóły: [docs/workflows/](docs/workflows/).

## Remotes

```sh
git remote -v
# origin  → pythonms/hello-priv
# public  → pythonms/hello-pub
```
