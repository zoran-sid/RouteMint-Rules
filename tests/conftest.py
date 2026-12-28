from __future__ import annotations

import os
import shutil
from pathlib import Path

import pytest

from builder.build import BuildResult, build
from builder.config import Paths

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def paths(tmp_path_factory) -> Paths:
    # Keep the build that CI validated intact for the publishing job.
    root = tmp_path_factory.mktemp("routemint-build")
    for name in ("sources", "presets", "templates"):
        shutil.copytree(ROOT / name, root / name)
    for name in ("budgets.yaml", "repo.yaml", "upstreams.yaml"):
        shutil.copy2(ROOT / name, root / name)
    (ROOT / ".cache").mkdir(exist_ok=True)
    (root / ".cache").symlink_to(ROOT / ".cache", target_is_directory=True)
    return Paths(root)


@pytest.fixture(scope="session")
def mihomo_bin() -> Path | None:
    explicit = os.environ.get("ROUTEMINT_MIHOMO_BIN")
    if explicit and Path(explicit).is_file():
        return Path(explicit).resolve()
    local = ROOT / ".cache" / "bin" / "mihomo"
    return local.resolve() if local.is_file() else None


@pytest.fixture(scope="session")
def singbox_bin() -> Path | None:
    explicit = os.environ.get("ROUTEMINT_SINGBOX_BIN")
    if explicit and Path(explicit).is_file():
        return Path(explicit).resolve()
    candidates = sorted((ROOT / ".cache" / "bin").glob("**/sing-box"))
    return candidates[0].resolve() if candidates else None


@pytest.fixture(scope="session")
def built(paths: Paths, mihomo_bin: Path | None, singbox_bin: Path | None) -> BuildResult:
    """Build once per test session; the fetch cache makes this cheap."""
    return build(
        paths,
        offline=bool(os.environ.get("ROUTEMINT_OFFLINE")),
        mihomo_bin=mihomo_bin,
        singbox_bin=singbox_bin,
    )


@pytest.fixture(scope="session")
def preset_map(built: BuildResult) -> dict:
    return {preset.id: preset for preset in built.presets}
