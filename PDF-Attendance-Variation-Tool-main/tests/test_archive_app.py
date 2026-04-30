import io
from pathlib import Path
import sys

from scripts.archive_app import archive_app


def test_archive_dry_run(tmp_path, capsys):
    # Create a fake app dir
    repo_root = tmp_path / "repo"
    app_dir = repo_root / "app"
    app_dir.mkdir(parents=True)

    # Run dry-run
    ret = archive_app(repo_root, dry_run=True)
    captured = capsys.readouterr()

    assert ret == 0
    assert "Dry run: would move" in captured.out
    assert app_dir.exists()
