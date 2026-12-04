"""Run the pinned Lateralus stdlib.time tutorial vectors under UTC."""

import os
import subprocess
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
LTL_TEST = ROOT / "tests" / "stdlib_time_tutorial.ltl"


def test_stdlib_time_tutorial_pinned_vectors() -> None:
    # stdlib.time formats through the host's localtime(). The pinned vector is
    # intentionally evaluated in UTC so it is deterministic on CI runners.
    if os.name == "nt":
        pytest.skip("The pinned localtime vector is exercised on POSIX CI with TZ=UTC.")

    env = os.environ.copy()
    env["TZ"] = "UTC"
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "lateralus_lang",
            "test",
            str(LTL_TEST),
        ],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )

    assert result.returncode == 0, (
        "Lateralus stdlib.time tutorial tests failed.\n"
        f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
    )
    assert "3 passed" in result.stdout
    assert "0 failed" in result.stdout
