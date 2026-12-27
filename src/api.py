"""Upload a land record (PDF or image) and get structured JSON back."""
import json
import subprocess
import tempfile
from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile

from src.table_extractor import extract

ALLOWED = {".pdf", ".jpg", ".jpeg", ".png"}

app = FastAPI(title="IntelliDigi API")


@app.get("/health")
def health():
    return {"status": "ok"}


# A plain "def" lets FastAPI run this slow job without freezing the server.
@app.post("/predict")
def predict(file: UploadFile = File(...)):
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED:
        raise HTTPException(400, "Upload a PDF, JPG or PNG file")

    # The upload and OCR output are deleted when this block ends.
    with tempfile.TemporaryDirectory() as folder:
        upload = Path(folder) / f"upload{suffix}"
        upload.write_bytes(file.file.read())
        output = Path(folder) / "ocr"

        run = subprocess.run(["surya_ocr", str(upload), "--output_dir", str(output)])
        results = output / "upload" / "results.json"
        if run.returncode != 0 or not results.exists():
            raise HTTPException(500, "OCR failed. Check the server terminal.")

        data = extract(json.loads(results.read_text(encoding="utf-8")))

    return {"success": True, "filename": file.filename, "data": data}