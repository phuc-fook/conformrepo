"""Build locally and exercise both distributions outside the checkout (Python 3.12+)."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def verify(artifact: Path, source: Path, work: Path) -> None:
    print(f"Checking {artifact.name}", flush=True)
    venv.create(work / "env", with_pip=True)
    scripts = work / "env" / ("Scripts" if os.name == "nt" else "bin")
    python = scripts / ("python.exe" if os.name == "nt" else "python")
    cli = scripts / ("conformrepo.exe" if os.name == "nt" else "conformrepo")
    subprocess.run([python, "-I", "-m", "pip", "install", "--no-cache-dir", artifact],
                   cwd=work, check=True)
    subprocess.run([python, "-I", "-m", "pip", "check"], cwd=work, check=True)
    subprocess.run([python, "-I", "-m", "unittest", "discover", "-s", "tests", "-q"],
                   cwd=source, check=True)

    sample = shutil.copytree(source / "examples/device-spec", work / "sample")
    command = [cli, "check", "--config", "sample/conformrepo.yaml"]
    clean = subprocess.check_output(command, cwd=work)
    report = json.loads(clean)
    if report["outcome"] != "PASS" or report["findings"] or report["exit_code"] != 0:
        raise RuntimeError(f"Unexpected quickstart report: {report}")

    with (sample / "specs/overview.md").open("a", encoding="utf-8") as doc:
        doc.write("\n[Missing](./missing.yaml)\n")
    broken = subprocess.run(command, cwd=work, stdout=subprocess.PIPE)
    report = json.loads(broken.stdout)
    if (broken.returncode != 1 or report["exit_code"] != 1
            or report["outcome"] != "CONFORMANCE_FAIL"
            or [f["code"] for f in report["findings"]] != ["REFERENCE_TARGET_MISSING"]):
        raise RuntimeError(f"Unexpected broken-link report: {report}")


def main() -> None:
    # Keep a developer's editable install and previous dist/ files out of the check.
    for key in ("PYTHONPATH", "PYTHONHOME", "PIP_TARGET", "PIP_PREFIX", "PIP_USER"):
        os.environ.pop(key, None)
    with tempfile.TemporaryDirectory() as directory:
        tmp = Path(directory)
        dist = tmp / "dist"
        subprocess.run([sys.executable, "-m", "build", "--outdir", dist],
                       cwd=ROOT, check=True)
        wheel, = dist.glob("*.whl")
        sdist, = dist.glob("*.tar.gz")
        with tarfile.open(sdist) as archive:
            archive.extractall(tmp / "unpacked", filter="data")
        source, = (tmp / "unpacked").iterdir()
        # unittest discovery alone can succeed with zero or missing modules.
        for test in (ROOT / "tests").glob("test_*.py"):
            if not (source / "tests" / test.name).is_file():
                raise RuntimeError(f"Test missing from sdist: {test.name}")
        for artifact, name in ((wheel, "wheel"), (sdist, "sdist")):
            verify(artifact, source, tmp / name)
    print("Wheel and sdist checks passed.")


if __name__ == "__main__":
    main()
