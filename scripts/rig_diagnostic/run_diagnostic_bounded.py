#!/usr/bin/env python3
"""Run bounded Blender diagnostics and bypass slow native teardown on success or error."""
import os
import runpy
import sys
import traceback

try:
    runpy.run_path("scripts/rig_diagnostic/diagnose_melika_rig_fit.py", run_name="__main__")
except BaseException:
    traceback.print_exc()
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(1)
sys.stdout.flush()
sys.stderr.flush()
os._exit(0)
