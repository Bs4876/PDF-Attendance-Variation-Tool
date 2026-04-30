from abc import ABC, abstractmethod
from src.attendance_report.domain.models import AttendanceReport

class BaseReportParser(ABC):
    @abstractmethod
    def parse(self, file_path: str) -> AttendanceReport:
        """
        מקבל נתיב לקובץ PDF ומחזיר אובייקט נתונים מובנה.
        כל Parser (TypeA/TypeB) יממש את זה אחרת.
        """
        pass
