"""Build Starried using the pinned rack sources."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
leader = root / "In-The-Box"
expected = "b591400837b600339c0036b236d5883c83873900"
if not (leader / "tools/build_individual.py").is_file():
    raise SystemExit("Clone with --recursive or run git submodule update --init")
if subprocess.check_output(["git", "-C", leader, "rev-parse", "HEAD"], text=True).strip() != expected:
    raise SystemExit("Run git submodule update --init to select the matching rack revision")
subprocess.run([sys.executable, leader / "tools/build_individual.py", "starried",
                "--output", root / "dist"], check=True)
