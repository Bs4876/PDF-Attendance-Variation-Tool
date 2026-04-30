from abc import ABC, abstractmethod
from src.attendance_report.domain.models import AttendanceReport


class BaseResponseGenerator(ABC):
    @abstractmethod
    def calculate_variation(self, data: AttendanceReport) -> AttendanceReport:
        pass
