"""Legacy `app` package placeholder.

The repository migrated code into `src/attendance_report/`. The files under
`app/` are retained as small compatibility shims (modules that re-export the
migrated implementations). This file is intentionally minimal so normal
`import app.classifier` will resolve to `app/classifier.py` in the same folder.
"""

__all__ = []
