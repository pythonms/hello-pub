from fastapi import FastAPI

from hello_app import __version__

app = FastAPI(title="hello-app", version=__version__)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "hello from hello-priv → hello-pub practice app"}


@app.get("/health")
def health() -> dict[str, str]:
    """Return the health of the app."""
    return {"status": "ok"}


@app.get("/version")
def version() -> dict[str, str]:
    """Return the version of the app."""
    return {"version": __version__}
