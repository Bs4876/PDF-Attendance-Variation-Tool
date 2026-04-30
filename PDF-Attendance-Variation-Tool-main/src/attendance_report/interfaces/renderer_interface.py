from abc import ABC, abstractmethod
from src.attendance_report.domain.models import AttendanceReport


class BaseRenderer(ABC):
    @abstractmethod
    def render(self, report: AttendanceReport, output_path: str):
        pass
