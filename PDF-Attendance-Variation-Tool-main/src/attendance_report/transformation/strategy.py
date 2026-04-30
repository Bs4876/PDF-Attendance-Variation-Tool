from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from src.attendance_report.domain.models import AttendanceRow, AttendanceReport
from src.attendance_report.logic.rules import CalculateTypeAHoursRule, CalculateTypeBOvertimeRule


class BaseTransformationStrategy(ABC):
    @abstractmethod
    def transform_row(self, row: AttendanceRow, rules: Any, seed: int) -> AttendanceRow:
        pass


class TypeATransformationStrategy(BaseTransformationStrategy):
    def transform_row(self, row: AttendanceRow, rules: Any, seed: int) -> AttendanceRow:
        # Apply a fixed deterministic shift from rules if present.
        if isinstance(rules, dict) and rules.get('time_shift_minutes') is not None:
            try:
                from datetime import datetime, timedelta

                fmt = "%H:%M"
                shift = int(rules.get('time_shift_minutes'))
                if row.start_time:
                    s = datetime.strptime(row.start_time, fmt) + timedelta(minutes=shift)
                    row.start_time = s.strftime(fmt)
                if row.end_time:
                    e = datetime.strptime(row.end_time, fmt) + timedelta(minutes=shift)
                    row.end_time = e.strftime(fmt)
            except Exception:
                # If parsing fails, ignore and continue — validation will catch it
                pass

        # Reuse existing generator logic but operate at per-row granularity and
        # return a new AttendanceRow (here we mutate the object for simplicity
        # because AttendanceRow in this project is mutable).
        rules_list = [CalculateTypeAHoursRule(hourly_rate=rules.get('hourly_rate', 30.65) if isinstance(rules, dict) else 30.65)]
        new_row = row
        if new_row.total_hours <= 0:
            new_row.start_time = None
            new_row.end_time = None
            return new_row

        if not new_row.start_time or not new_row.end_time:
            from datetime import datetime, timedelta
            base = datetime.strptime("08:30", "%H:%M")
            fixed_shift = rules.get('time_shift_minutes') if isinstance(rules, dict) else None
            if fixed_shift is not None:
                start = base + timedelta(minutes=int(fixed_shift))
            else:
                checksum = seed
                shift = (checksum % 7) * 5
                start = base + timedelta(minutes=shift)
            end = start + timedelta(hours=new_row.total_hours)
            new_row.start_time = start.strftime("%H:%M")
            new_row.end_time = end.strftime("%H:%M")

        for r in rules_list:
            new_row = r.apply(new_row)

        return new_row


class TypeBTransformationStrategy(BaseTransformationStrategy):
    def transform_row(self, row: AttendanceRow, rules: Any, seed: int) -> AttendanceRow:
        # Apply fixed shift first (if provided)
        if isinstance(rules, dict) and rules.get('time_shift_minutes') is not None:
            try:
                from datetime import datetime, timedelta

                fmt = "%H:%M"
                shift = int(rules.get('time_shift_minutes'))
                if row.start_time:
                    s = datetime.strptime(row.start_time, fmt) + timedelta(minutes=shift)
                    row.start_time = s.strftime(fmt)
                if row.end_time:
                    e = datetime.strptime(row.end_time, fmt) + timedelta(minutes=shift)
                    row.end_time = e.strftime(fmt)
            except Exception:
                pass

        rules_list = [CalculateTypeBOvertimeRule()]
        new_row = row
        if new_row.total_hours <= 0:
            new_row.start_time = None
            new_row.end_time = None
            new_row.overtime_shabbat = 0.0
            new_row.overtime_125 = 0.0
            new_row.overtime_150 = 0.0
            return new_row

        if not new_row.start_time or not new_row.end_time:
            from datetime import datetime, timedelta
            base = datetime.strptime("08:00", "%H:%M")
            fixed_shift = rules.get('time_shift_minutes') if isinstance(rules, dict) else None
            if fixed_shift is not None:
                start = base + timedelta(minutes=int(fixed_shift))
            else:
                checksum = seed
                shift = (checksum % 7) * 5
                start = base + timedelta(minutes=shift)
            end = start + timedelta(hours=new_row.total_hours + 0.5)
            new_row.start_time = start.strftime("%H:%M")
            new_row.end_time = end.strftime("%H:%M")

        for r in rules_list:
            new_row = r.apply(new_row)

        return new_row
