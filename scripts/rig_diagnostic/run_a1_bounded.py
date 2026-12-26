#!/usr/bin/env python3
"""Run the A1 Blender script and exit without Blender's slow native shutdown path."""
import os
import runpy
import sys
import traceback

try:
    runpy.run_path("scripts/authoring/build_melika_base.py", run_name="__main__")
except SystemExit as exc:
    code = exc.code
    if code not in (None, 0):
        print(f"A1 script SystemExit: {code}", file=sys.stderr, flush=True)
    result = 0 if code in (None, 0) else (code if isinstance(code, int) else 1)
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(result)
except BaseException:
    traceback.print_exc()
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(1)
sys.stdout.flush()
sys.stderr.flush()
os._exit(0)
