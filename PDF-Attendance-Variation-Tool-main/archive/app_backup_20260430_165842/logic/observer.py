from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class RowTransformedEvent:
    report_type: str
    original_row: Any
    transformed_row: Any


@dataclass(frozen=True)
class ReportCompleteEvent:
    report_type: str
    row_count: int
    fallback_count: int


class TransformationObserver(ABC):
    @abstractmethod
    def on_row_transformed(self, event: RowTransformedEvent) -> None:
        pass

    @abstractmethod
    def on_report_complete(self, event: ReportCompleteEvent) -> None:
        pass


class LoggingObserver(TransformationObserver):
    def __init__(self, logger=None):
        import logging

        self._logger = logger or logging.getLogger(__name__)

    def on_row_transformed(self, event: RowTransformedEvent) -> None:
        self._logger.debug("[%s] row transformed: %s", event.report_type, getattr(event, 'original_row', None))

    def on_report_complete(self, event: ReportCompleteEvent) -> None:
        self._logger.info("[%s] transformation complete: %d rows, %d fallbacks", event.report_type, event.row_count, event.fallback_count)


class AuditObserver(TransformationObserver):
    def __init__(self) -> None:
        self._rows = []
        self._complete = None

    def on_row_transformed(self, event: RowTransformedEvent) -> None:
        self._rows.append(event)

    def on_report_complete(self, event: ReportCompleteEvent) -> None:
        self._complete = event

    def summary(self) -> dict:
        return {
            'row_count': len(self._rows),
            'fallback_count': self._complete.fallback_count if self._complete else 0,
        }
