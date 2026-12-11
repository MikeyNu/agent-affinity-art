#!/usr/bin/env python3
"""Run standard-library regression suites without requiring a renderer."""
import subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def main():
    tests=sorted(ROOT.glob("test-*.py"))
    if not tests:raise SystemExit("No tests found")
    failed=[]
    for p in tests:
        print("RUN",p.name,flush=True)
        result=subprocess.run([sys.executable,str(p)],cwd=ROOT)
        if result.returncode:failed.append(p.name)
    print("FAILED: "+", ".join(failed) if failed else "All regression suites passed. Not artistic acceptance.")
    return int(bool(failed))
if __name__=="__main__":raise SystemExit(main())
