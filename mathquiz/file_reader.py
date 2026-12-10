"""Membaca .txt, .docx, dan PDF yang memiliki lapisan teks."""
from __future__ import annotations

import io
from pathlib import Path


def baca_file(nama: str, data: bytes) -> str:
    ext = Path(nama).suffix.lower()
    if ext == ".txt":
        try:
            return data.decode("utf-8-sig")
        except UnicodeDecodeError:
            return data.decode("cp1252", errors="replace")
    if ext == ".docx":
        from docx import Document
        dok = Document(io.BytesIO(data))
        return "\n\n".join(p.text for p in dok.paragraphs if p.text.strip())
    if ext == ".pdf":
        from pypdf import PdfReader
        pembaca = PdfReader(io.BytesIO(data))
        teks = "\n\n".join((hal.extract_text() or "") for hal in pembaca.pages).strip()
        if not teks:
            raise ValueError("PDF tidak memiliki teks yang dapat diekstrak. PDF hasil scan/foto belum didukung.")
        return teks
    raise ValueError("Format belum didukung. Gunakan .txt, .docx, atau .pdf.")
