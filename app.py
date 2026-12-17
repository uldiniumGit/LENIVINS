from pathlib import Path

from flask import Flask, Response


BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__)


@app.get("/")
def dashboard() -> Response:
    page = (BASE_DIR / "index.html").read_text(encoding="utf-8")
    return Response(page, mimetype="text/html")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


if __name__ == "__main__":
    from waitress import serve

    serve(app, host="0.0.0.0", port=8000)
