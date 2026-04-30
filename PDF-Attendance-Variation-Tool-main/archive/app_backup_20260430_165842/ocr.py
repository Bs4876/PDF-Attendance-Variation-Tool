from __future__ import annotations

from typing import Any


def image_to_text(image: Any, lang: str | None = None) -> str:
    """Run Tesseract OCR on a PIL Image-like object and return raw text.

    Import pytesseract lazily so importing this module doesn't raise an
    ImportError when the optional dependency is not installed. Callers that
    don't need OCR won't be affected.
    """
    try:
        import pytesseract  # type: ignore
    except Exception as exc:  # pragma: no cover - environment dependent
        raise RuntimeError("pytesseract is required for OCR but is not installed") from exc

    config = "" if lang is None else f"-l {lang}"
    return pytesseract.image_to_string(image, config=config)


def pdf_page_pixels_to_text(page_image: Any) -> str:
    """Accepts a pillow-like image (page raster) and returns OCR text.

    The function assumes the caller has converted the PDF page to a PIL
    Image or compatible object. Importing Pillow is left to the caller; if
    the environment lacks it a runtime error will be raised when this
    function is invoked.
    """
    return image_to_text(page_image, lang=None)
