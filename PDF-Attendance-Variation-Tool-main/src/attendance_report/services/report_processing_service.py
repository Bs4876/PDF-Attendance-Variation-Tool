from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from src.attendance_report.factory import ReportFactory
from src.attendance_report.logic.observer import TransformationObserver, LoggingObserver, AuditObserver, RowTransformedEvent, ReportCompleteEvent
from src.attendance_report.config.rules import DEFAULT_RULES_PROVIDER, RulesProvider
from src.attendance_report.transformation.service import TransformationService
from src.attendance_report.transformation.strategy import TypeATransformationStrategy, TypeBTransformationStrategy


@dataclass
class ProcessedReportResult:
    input_path: str
    output_path: str
    report_data: object


class ReportProcessingService:
    def __init__(self, *, observers: Iterable[TransformationObserver] | None = None, rules_provider: RulesProvider | None = None, validate: bool = True) -> None:
        self._observers = list(observers) if observers is not None else [LoggingObserver()]
        self._rules_provider = rules_provider or DEFAULT_RULES_PROVIDER
        self._validate = validate

    def _notify_row(self, report_type: str, original_row, transformed_row) -> None:
        event = RowTransformedEvent(report_type=report_type, original_row=original_row, transformed_row=transformed_row)
        for o in self._observers:
            o.on_row_transformed(event)

    def _notify_complete(self, report_type: str, row_count: int, fallback_count: int) -> None:
        event = ReportCompleteEvent(report_type=report_type, row_count=row_count, fallback_count=fallback_count)
        for o in self._observers:
            o.on_report_complete(event)

    def process(self, input_path: str, output_path: str) -> ProcessedReportResult:
        parser, generator, renderer = ReportFactory.get_tools(input_path)
        report_data = parser.parse(input_path)
        # Build transformation registry and run the service (Strategy + Decorator)
        registry = {
            "TYPE_A": TypeATransformationStrategy(),
            "TYPE_B": TypeBTransformationStrategy(),
        }

        transformation_service = TransformationService(
            strategy_registry=registry,
            rules_provider=self._rules_provider,
            observers=self._observers,
        )

        transformed = transformation_service.transform(report_data)

        renderer.render(transformed, output_path)
        return ProcessedReportResult(input_path=input_path, output_path=output_path, report_data=transformed)
