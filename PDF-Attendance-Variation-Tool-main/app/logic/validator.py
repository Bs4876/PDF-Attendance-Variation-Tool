from __future__ import annotations

from typing import Any

try:
    # Prefer the src implementation
    from src.attendance_report.interfaces.generator_interface import BaseResponseGenerator
except Exception:
    # Fallback to a minimal local definition
    from abc import ABC, abstractmethod

    class BaseResponseGenerator(ABC):
        @abstractmethod
        def calculate_variation(self, data: Any) -> Any:  # pragma: no cover - fallback
            raise NotImplementedError()


class ValidatingGeneratorDecorator(BaseResponseGenerator):
    """Wraps a BaseResponseGenerator and validates produced AttendanceReport.

    Minimal validation: ensures each row with start/end times has end after start.
    """

    def __init__(self, inner: BaseResponseGenerator) -> None:
        self._inner = inner

    def calculate_variation(self, data: Any) -> Any:
        result = self._inner.calculate_variation(data)
        for r in getattr(result, 'rows', []):
            st = getattr(r, 'start_time', None)
            et = getattr(r, 'end_time', None)
            if st and et:
                try:
                    from datetime import datetime

                    fmt = "%H:%M"
                    s = datetime.strptime(st, fmt)
                    e = datetime.strptime(et, fmt)
                    if e <= s:
                        raise ValueError(f"end_time {et} is not after start_time {st}")
                except ValueError:
                    raise
        return result
