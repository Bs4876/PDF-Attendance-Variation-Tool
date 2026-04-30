from __future__ import annotations

from typing import Any

def image_to_text(image: Any, lang: str = "eng+heb", psm: int = 6) -> str:
    try:
        import pytesseract  # type: ignore
    except Exception as exc:  # pragma: no cover - runtime
        raise RuntimeError("pytesseract is required for OCR. Install pytesseract and Tesseract-OCR on your system.") from exc

    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    return pytesseract.image_to_string(image, lang=lang, config=f"--psm {psm}")


def pdf_page_pixels_to_text(image: Any) -> str:
    # thin wrapper for readability in factory
    return image_to_text(image)
from app.ocr import image_to_text, pdf_page_pixels_to_text

__all__ = ["image_to_text", "pdf_page_pixels_to_text"]
