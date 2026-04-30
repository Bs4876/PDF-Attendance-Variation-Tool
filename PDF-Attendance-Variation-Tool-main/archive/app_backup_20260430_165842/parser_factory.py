from __future__ import annotations

from typing import Tuple


# Return lazy descriptors (module path, class name) so callers can import
# and instantiate only when needed. This avoids importing heavy dependencies
# (OCR libraries) during test collection or module import-time.
def get_tools_for_type(type_token: str) -> Tuple[Tuple[str, str], Tuple[str, str], Tuple[str, str]]:
    t = type_token.upper()
    if t == "TYPE_A":
        return (
            ("app.parsers.type_a_parser", "TypeAParser"),
            ("app.generators.type_a_generator", "TypeAResponseGenerator"),
            ("app.renderers.type_a_renderer", "TypeARenderer"),
        )
    if t == "TYPE_B":
        return (
            ("app.parsers.type_b_parser", "TypeBParser"),
            ("app.generators.type_b_generator", "TypeBResponseGenerator"),
            ("app.renderers.type_b_renderer", "TypeBRenderer"),
        )
    raise ValueError(f"Unknown report type: {type_token}")
