"""Single-port local production entry point."""
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from .chat_app import app

DIST=Path(__file__).resolve().parents[1]/"frontend"/"dist"
if not (DIST/"index.html").is_file():
    raise RuntimeError("FRONTEND_BUILD_REQUIRED")
@app.get("/",include_in_schema=False)
def home():
    return FileResponse(DIST/"index.html",headers={"Cache-Control":"no-store"})
app.mount("/assets",StaticFiles(directory=DIST/"assets"),name="assets")
@app.get("/manifest.webmanifest",include_in_schema=False)
def manifest():
    return FileResponse(DIST/"manifest.webmanifest",media_type="application/manifest+json")
@app.get("/office-icon.svg",include_in_schema=False)
def icon():
    return FileResponse(DIST/"office-icon.svg",media_type="image/svg+xml")
