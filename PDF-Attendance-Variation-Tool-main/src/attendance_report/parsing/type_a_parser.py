from src.attendance_report.interfaces.parser_interface import BaseReportParser
from src.attendance_report.domain.models import AttendanceReport
from src.attendance_report.services.type_a_extraction_service import TypeAExtractionService

class TypeAParser(BaseReportParser):
    def __init__(self):
        self._service = TypeAExtractionService()

    def parse(self, file_path: str) -> AttendanceReport:
        return self._service.extract(file_path)
