import os
import sys
import traceback
import importlib.util
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(__file__))
TEST_DIR = os.path.join(ROOT, 'tests')
sys.path.insert(0, ROOT)

results = []

for fname in sorted(os.listdir(TEST_DIR)):
    if not fname.endswith('.py'):
        continue
    fpath = os.path.join(TEST_DIR, fname)
    mod_name = f"tests.{os.path.splitext(fname)[0]}"
    spec = importlib.util.spec_from_file_location(mod_name, fpath)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except Exception:
        results.append((fname, 'IMPORT_ERROR', traceback.format_exc()))
        continue

    # find test_ callables at module level
    test_funcs = [getattr(mod, n) for n in dir(mod) if n.startswith('test_')]
    if not test_funcs:
        results.append((fname, 'NO_TESTS', 'No test functions found'))
        continue

    for func in test_funcs:
        try:
            # Basic fixture support: provide tmp_path and capsys if the test asks for them
            import inspect

            sig = inspect.signature(func)
            kwargs = {}
            if 'tmp_path' in sig.parameters:
                from tempfile import TemporaryDirectory
                td = TemporaryDirectory()
                kwargs['tmp_path'] = Path(td.name)
                # keep td alive by attaching to kwargs so it isn't GC'd immediately
                kwargs['_tmpdir_obj'] = td
            if 'capsys' in sig.parameters:
                class _Capture:
                    def __init__(self):
                        self._buf = []

                    def write(self, s):
                        self._buf.append(str(s))

                    def readouterr(self):
                        return type('O', (), {'out': ''.join(self._buf), 'err': ''})()

                cap = _Capture()
                # Monkeypatch sys.stdout temporarily
                _orig_stdout = sys.stdout
                sys.stdout = cap
                kwargs['capsys'] = cap

            # Call the test function
            func(**{k: v for k, v in kwargs.items() if not k.startswith('_')})

            # restore stdout if we replaced it
            if 'capsys' in sig.parameters:
                sys.stdout = _orig_stdout

            # cleanup TemporaryDirectory if created
            if '_tmpdir_obj' in kwargs:
                kwargs['_tmpdir_obj'].cleanup()

            results.append((f"{fname}::{func.__name__}", 'PASS', ''))
        except AssertionError as ae:
            results.append((f"{fname}::{func.__name__}", 'FAIL', str(ae)))
        except Exception:
            results.append((f"{fname}::{func.__name__}", 'ERROR', traceback.format_exc()))

# Print summary
passed = [r for r in results if r[1] == 'PASS']
failed = [r for r in results if r[1] != 'PASS']

print(f"Ran {len(results)} tests: {len(passed)} passed, {len(failed)} failed")
for name, status, info in results:
    if status != 'PASS':
        print('---')
        print(name, status)
        print(info)

# exit with non-zero if failures
sys.exit(0 if not failed else 2)
