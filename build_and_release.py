from __future__ import annotations

import shutil
import subprocess
import sys
from os import environ, getenv
from pathlib import Path
from typing import no_type_check

from dotenv import load_dotenv

_ = load_dotenv()


@no_type_check
def run_cmd(
    cmd: str, *, cwd: Path | None = None, capture: bool = False
) -> subprocess.CompletedProcess:
    """Run a shell command and optionally capture its output."""
    print(f"> {cmd}")
    result = subprocess.run(
        cmd,
        shell=True,
        cwd=cwd,
        check=True,
        text=True,
        capture_output=capture,
    )
    if capture:
        print(result.stdout)
        if result.stderr:
            print(result.stderr, file=sys.stderr)
    return result


@no_type_check
def main() -> None:
    # Locally the token comes from .env, in CI from the PIPY_TOKEN secret.
    token = getenv("PIPY_TOKEN")
    if not token:
        raise RuntimeError("Environment variable 'PIPY_TOKEN' not set")

    # 1. Remove old builds
    dist_dir = Path("dist")
    if dist_dir.exists():
        shutil.rmtree(dist_dir)
        print("> Removed dist/")

    # 2. Build the package
    run_cmd(f"{sys.executable} -m build")

    # 3. Upload to PyPI. The token is handed to twine through the environment
    #    so it never shows up in the echoed command or the process list.
    environ["TWINE_USERNAME"] = "__token__"
    environ["TWINE_PASSWORD"] = token
    run_cmd(
        f"{sys.executable} -m twine upload --non-interactive --skip-existing dist/*"
    )


if __name__ == "__main__":
    main()
