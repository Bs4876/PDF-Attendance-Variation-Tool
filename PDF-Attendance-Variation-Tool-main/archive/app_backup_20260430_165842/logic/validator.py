from __future__ import annotations

from typing import Any

from app.interfaces.generator_interface import BaseResponseGenerator


class ValidatingGeneratorDecorator(BaseResponseGenerator):
    """Wraps a BaseResponseGenerator and validates produced AttendanceReport.

    This is intentionally minimal: it checks that each row with start/end
    times has end after start. More validation rules can be added later or
    made rule-driven via RulesProvider.
    """

    def __init__(self, inner: BaseResponseGenerator) -> None:
        self._inner = inner

    def calculate_variation(self, data: Any) -> Any:
        result = self._inner.calculate_variation(data)
        # perform simple validation pass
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
                        raise ValueError(f"end_time {et} is not after start_time {st} for date {getattr(r,'date',None)}")
                except ValueError:
                    # bubble up as simple exception for now
                    raise
        return result
