from app import ocr as ocr_module
from app import classifier as classifier_module
from app import parser_factory as parser_factory


class ReportFactory:
    @staticmethod
    def get_tools(file_path: str):
        # Try fast text extraction first. Import pdfplumber lazily because
        # it's an optional heavy dependency and may not be installed in dev
        # environments. If it's missing, fall back to empty text so the
        # classifier still runs on a best-effort basis.
        text = ""
        try:
            import pdfplumber

            with pdfplumber.open(file_path) as pdf:
                first_page = pdf.pages[0]
                text = first_page.extract_text() or ""

                if not text.strip():
                    try:
                        img = first_page.to_image(resolution=150).original
                        text = ocr_module.pdf_page_pixels_to_text(img)
                    except Exception:
                        text = ""
        except Exception:
            # pdfplumber not available or failed — leave text empty
            text = ""

        normalized_text = text.replace("\n", " ")
        type_token = classifier_module.classify_text(normalized_text)
        parser_desc, generator_desc, renderer_desc = parser_factory.get_tools_for_type(type_token)

        def _instantiate(desc):
            module_path, cls_name = desc
            mod = __import__(module_path, fromlist=[cls_name])
            cls = getattr(mod, cls_name)
            return cls()

        return _instantiate(parser_desc), _instantiate(generator_desc), _instantiate(renderer_desc)