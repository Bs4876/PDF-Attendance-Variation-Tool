from __future__ import annotations

from typing import Tuple

def get_tools_for_type(type_token: str) -> Tuple[Tuple[str, str], Tuple[str, str], Tuple[str, str]]:
    t = type_token.upper()
    if t == "TYPE_A":
        return (
            ("src.attendance_report.parsing.type_a_parser", "TypeAParser"),
            ("src.attendance_report.generation.type_a_generator", "TypeAResponseGenerator"),
            ("src.attendance_report.generation.type_a_renderer", "TypeARenderer"),
        )
    if t == "TYPE_B":
        return (
            ("src.attendance_report.parsing.type_b_parser", "TypeBParser"),
            ("src.attendance_report.generation.type_b_generator", "TypeBResponseGenerator"),
            ("src.attendance_report.generation.type_b_renderer", "TypeBRenderer"),
        )
    raise ValueError(f"Unknown report type: {type_token}")


def get_parser(type_token: str):
    parser_desc, _, _ = get_tools_for_type(type_token)
    module_path, cls_name = parser_desc
    mod = __import__(module_path, fromlist=[cls_name])
    return getattr(mod, cls_name)()


__all__ = ["get_parser", "get_tools_for_type"]
