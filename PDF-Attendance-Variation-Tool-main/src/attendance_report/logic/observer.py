from __future__ import annotations

from dataclasses import dataclass
import logging


@dataclass
class RowTransformedEvent:
    report_type: str
    original_row: object
    transformed_row: object


@dataclass
class ReportCompleteEvent:
    report_type: str
    row_count: int
    fallback_count: int


class TransformationObserver:
    def on_row_transformed(self, event: RowTransformedEvent) -> None:
        pass

    def on_report_complete(self, event: ReportCompleteEvent) -> None:
        pass


class LoggingObserver(TransformationObserver):
    def __init__(self, logger: logging.Logger | None = None):
        self._logger = logger or logging.getLogger(__name__)

    def on_row_transformed(self, event: RowTransformedEvent) -> None:
        self._logger.info('Row transformed: %s -> %s', event.original_row, event.transformed_row)

    def on_report_complete(self, event: ReportCompleteEvent) -> None:
        self._logger.info('Report complete: %s rows, %s fallbacks', event.row_count, event.fallback_count)


class AuditObserver(TransformationObserver):
    def on_row_transformed(self, event: RowTransformedEvent) -> None:
        # In real system, this would write to an audit log or DB
        pass

    def on_report_complete(self, event: ReportCompleteEvent) -> None:
        pass
