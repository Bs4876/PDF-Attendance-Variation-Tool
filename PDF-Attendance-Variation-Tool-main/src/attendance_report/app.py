from src.attendance_report.services.report_processing_service import ReportProcessingService


def process_pdf(*args, **kwargs):
    svc = ReportProcessingService()
    return svc.process(*args, **kwargs)
