"""Tiny FastAPI demo for practicing priv → pub releases."""

from importlib.metadata import PackageNotFoundError, version


def read_version() -> str:
    try:
        return version("hello-app")
    except PackageNotFoundError:
        from pathlib import Path

        root = Path(__file__).resolve().parents[2]
        text = root.joinpath("__version__.py").read_text(encoding="utf-8")
        for line in text.splitlines():
            if line.startswith("__version__"):
                return line.split("=", 1)[1].strip().strip("\"'")
        return "0.0.0"


__version__ = read_version()
