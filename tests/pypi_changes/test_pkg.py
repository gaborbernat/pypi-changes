from __future__ import annotations

from datetime import UTC, datetime
from typing import TYPE_CHECKING

from pypi_changes._pkg import Package  # ruff:ignore[import-private-name]  # test package model

if TYPE_CHECKING:
    from pathlib import Path

    from pypi_changes._pkg import Project, Release
    from tests.conftest import MakeDist


def test_ignore_dev_release(make_dist: MakeDist, tmp_path: Path) -> None:
    releases: Project = {"releases": {"1.0.0dev1": [{"version": "1.0.0dev1"}], "0.9.0": [{"version": "0.9.0"}]}}
    pkg = Package(make_dist(tmp_path, "a", "1.0.0"), info=releases)
    assert pkg.last_release == {"version": "0.9.0"}


def test_fallback_to_rc_release(make_dist: MakeDist, tmp_path: Path) -> None:
    pkg = Package(make_dist(tmp_path, "a", "1.0.0"), info={"releases": {"1.0.0rc1": [{"version": "1.0.0rc1"}]}})
    assert pkg.last_release == {"version": "1.0.0rc1"}


def test_ignore_yanked_release(make_dist: MakeDist, tmp_path: Path) -> None:
    releases: Project = {
        "releases": {
            "2.0.0": [{"version": "2.0.0", "yanked": True}, {"version": "2.0.0", "yanked": True}],
            "1.0.0": [{"version": "1.0.0", "yanked": False}],
        }
    }
    pkg = Package(make_dist(tmp_path, "a", "1.0.0"), info=releases)
    assert pkg.last_release == {"version": "1.0.0", "yanked": False}


def test_partially_yanked_release_is_available(make_dist: MakeDist, tmp_path: Path) -> None:
    wheel: Release = {"packagetype": "bdist_wheel", "version": "2.0.0", "yanked": True}
    sdist: Release = {"packagetype": "sdist", "version": "2.0.0", "yanked": False}
    pkg = Package(make_dist(tmp_path, "a", "1.0.0"), info={"releases": {"2.0.0": [wheel, sdist]}})
    assert pkg.last_release == sdist


def test_only_yanked_releases(make_dist: MakeDist, tmp_path: Path) -> None:
    release: Release = {"version": "1.0.0", "yanked": True}
    pkg = Package(make_dist(tmp_path, "a", "1.0.0"), info={"releases": {"1.0.0": [release]}})
    assert pkg.last_release == release


def test_fallback_skips_invalid_version(make_dist: MakeDist, tmp_path: Path) -> None:
    releases: Project = {"releases": {"1.0.0rc1": [{"version": "1.0.0rc1"}], "2004d": [{"version": "2004d"}]}}
    pkg = Package(make_dist(tmp_path, "a", "1.0.0rc1"), info=releases)
    assert pkg.last_release == {"version": "1.0.0rc1"}


def test_current_release_parse_ok(make_dist: MakeDist, tmp_path: Path) -> None:
    pkg = Package(make_dist(tmp_path, "a", "1.0.0"), info={"releases": {"1.0.0": [{"version": "1.0.0"}]}})
    assert pkg.current_release == {"version": "1.0.0"}


def test_current_release_empty(make_dist: MakeDist, tmp_path: Path) -> None:
    pkg = Package(make_dist(tmp_path, "a", "1.0.0"), info=None)
    assert pkg.current_release == {}


def test_last_release_at_synthesized(make_dist: MakeDist, tmp_path: Path) -> None:
    release: Release = {
        "version": "1.0.0",
        "upload_time_iso_8601": datetime(2021, 1, 1, tzinfo=UTC),
        "synthesized": True,
    }
    pkg = Package(make_dist(tmp_path, "a", "0.9.0"), info={"releases": {"1.0.0": [release]}})

    assert pkg.last_release_at is None


def test_last_release_at_real(make_dist: MakeDist, tmp_path: Path) -> None:
    upload_time = datetime(2021, 1, 1, tzinfo=UTC)
    release: Release = {"version": "1.0.0", "upload_time_iso_8601": upload_time}
    pkg = Package(make_dist(tmp_path, "a", "0.9.0"), info={"releases": {"1.0.0": [release]}})

    assert pkg.last_release_at == upload_time


def test_last_release_at_no_info(make_dist: MakeDist, tmp_path: Path) -> None:
    pkg = Package(make_dist(tmp_path, "a", "1.0.0"), info=None)

    assert pkg.last_release_at is None
