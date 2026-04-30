from __future__ import annotations

import logging
from typing import Callable

from src.attendance_report.transformation.strategy import (
    BaseTransformationStrategy,
    TypeATransformationStrategy,
    TypeBTransformationStrategy,
)
from src.attendance_report.config.rules import DEFAULT_RULES_PROVIDER, RulesProvider
from src.attendance_report.logic.observer import TransformationObserver, LoggingObserver, RowTransformedEvent, ReportCompleteEvent
from src.attendance_report.transformation.exceptions import TransformationError

logger = logging.getLogger(__name__)


class ValidatingStrategyDecorator(BaseTransformationStrategy):
    def __init__(self, inner: BaseTransformationStrategy) -> None:
        self._inner = inner

    def transform_row(self, row, rules, seed: int):
        result = self._inner.transform_row(row, rules, seed)
        # Minimal validation: exit after entry
        try:
            from datetime import datetime

            fmt = "%H:%M"
            if result.start_time and result.end_time:
                s = datetime.strptime(result.start_time, fmt)
                e = datetime.strptime(result.end_time, fmt)
                if e <= s:
                    raise TransformationError(f"end_time {result.end_time} is not after start_time {result.start_time}")
        except ValueError:
            raise TransformationError("Invalid time format")
        return result


class TransformationService:
    def __init__(
        self,
        strategy_registry: dict[str, BaseTransformationStrategy] | None = None,
        rules_provider: RulesProvider | None = None,
        observers: list[TransformationObserver] | None = None,
    ) -> None:
        if strategy_registry is not None:
            # Ensure all provided strategies are wrapped with the validator
            self._strategies = {
                k: (v if isinstance(v, ValidatingStrategyDecorator) else ValidatingStrategyDecorator(v))
                for k, v in strategy_registry.items()
            }
        else:
            self._strategies = {
                "TYPE_A": ValidatingStrategyDecorator(TypeATransformationStrategy()),
                "TYPE_B": ValidatingStrategyDecorator(TypeBTransformationStrategy()),
            }
        self._rules = rules_provider or DEFAULT_RULES_PROVIDER
        self._observers = observers if observers is not None else [LoggingObserver()]

    def _notify_row(self, report_type: str, original_row, transformed_row) -> None:
        event = RowTransformedEvent(report_type=report_type, original_row=original_row, transformed_row=transformed_row)
        for o in self._observers:
            o.on_row_transformed(event)

    def _notify_complete(self, report_type: str, row_count: int, fallback_count: int) -> None:
        event = ReportCompleteEvent(report_type=report_type, row_count=row_count, fallback_count=fallback_count)
        for o in self._observers:
            o.on_report_complete(event)

    def transform(self, report):
        report_type = report.report_type if hasattr(report, 'report_type') else 'UNKNOWN'
        strategy = self._strategies.get(report_type)
        if strategy is None:
            raise TransformationError(f"No strategy for {report_type}")

        transformed_rows = []
        fallback_count = 0
        for row in report.rows:
            seed = int(row.date.replace('/', '')) if hasattr(row, 'date') else 0
            try:
                new_row = strategy.transform_row(row, self._rules.get(report_type) if hasattr(self._rules, 'get') else {}, seed)
                transformed_rows.append(new_row)
                self._notify_row(report_type, row, new_row)
            except TransformationError as exc:
                logger.warning('Transformation failed for row %s; keeping original. %s', getattr(row,'date',None), exc)
                transformed_rows.append(row)
                fallback_count += 1

        report.rows = transformed_rows
        self._notify_complete(report_type, len(transformed_rows), fallback_count)
        return report
from src.attendance_report.services.report_processing_service import ReportProcessingService

__all__ = ["ReportProcessingService"]
