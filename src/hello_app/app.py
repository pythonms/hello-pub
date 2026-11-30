from fastapi import FastAPI

from hello_app import __version__

app = FastAPI(title="hello-app", version=__version__)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "hello from hello-priv → hello-pub practice app, smoke test"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/version")
def version() -> dict[str, str]:
    return {"version": __version__}
