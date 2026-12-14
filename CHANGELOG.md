# Changelog

<!-- towncrier release notes start -->

<a name="release-1-7-7"></a>

## 1.7.7 (2026-12-14)

<a name="release-1-7-7-performance"></a>

### Performance

- Defer unused package imports on Python 3.15 to reduce startup time
  ([#316](https://github.com/gaborbernat/pypi-changes/pull/316)) by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-7-7-packaging"></a>

### Packaging

- Distribution packagers can set `PYTHON_SBOM_DISABLE=1` to build wheels without installing `python-sbom`
  ([#330](https://github.com/gaborbernat/pypi-changes/pull/330)) by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-7-6"></a>

## 1.7.6 (2026-11-18)

<a name="release-1-7-6-packaging"></a>

### Packaging

- Every wheel now carries a [PEP 770](https://peps.python.org/pep-0770/) CycloneDX SBOM in its `.dist-info/sboms`
  directory, written at build time by [python-sbom](https://github.com/tox-dev/python-sbom)
  ([#303](https://github.com/gaborbernat/pypi-changes/pull/303)) by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-7-5"></a>

## 1.7.5 (2026-11-04)

<a name="release-1-7-4"></a>

## 1.7.4 (2026-10-27)

<a name="release-1-7-4-fixed"></a>

### Fixed

- Fix repository links in the PyPI project description ([#276](https://github.com/gaborbernat/pypi-changes/pull/276)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-7-3"></a>

## 1.7.3 (2026-10-19)

<a name="release-1-7-3-documentation"></a>

### Documentation

- GitHub release notes now link to their changelog sections, PyPI versions, and comparison ranges
  ([#272](https://github.com/gaborbernat/pypi-changes/pull/272)) by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-7-2"></a>

## 1.7.2 (2026-10-18)

<a name="release-1-7-2-documentation"></a>

### Documentation

- Link GitHub Releases from the README ([#269](https://github.com/gaborbernat/pypi-changes/pull/269)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-7-1"></a>

## 1.7.1 (2026-10-18)

<a name="release-1-7-0"></a>

## 1.7.0 (2026-10-10)

<a name="release-1-7-0-breaking-changes"></a>

<a name="release-1-7-0-added"></a>

### Added

- Require Python 3.11 ([#263](https://github.com/gaborbernat/pypi-changes/pull/263)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-7-0-changes"></a>

### Changes

- Use Python 3.15 by default ([#263](https://github.com/gaborbernat/pypi-changes/pull/263)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-6-0"></a>

## 1.6.0 (2026-07-20)

<a name="release-1-6-0-added"></a>

### Added

- Add Python 3.15 support ([#244](https://github.com/gaborbernat/pypi-changes/pull/244)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-5-1"></a>

## 1.5.1 (2026-03-01)

<a name="release-1-5-1-documentation"></a>

### Documentation

- Expand the README with task-focused documentation ([#208](https://github.com/gaborbernat/pypi-changes/pull/208)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-5-0"></a>

## 1.5.0 (2026-03-01)

<a name="release-1-5-0-added"></a>

### Added

- Highlight major updates in tree output ([#206](https://github.com/gaborbernat/pypi-changes/pull/206)) by
  [@gaborbernat](https://github.com/gaborbernat).
- Add `requirements.txt` output ([#207](https://github.com/gaborbernat/pypi-changes/pull/207)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-5-0-changes"></a>

### Changes

- Use `python` from `PATH` when the user does not specify an interpreter
  ([#204](https://github.com/gaborbernat/pypi-changes/pull/204)) by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-5-0-fixed"></a>

### Fixed

- Avoid invented timestamps for releases without artifacts
  ([#205](https://github.com/gaborbernat/pypi-changes/pull/205)) by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-4-0"></a>

## 1.4.0 (2025-10-09)

<a name="release-1-4-0-breaking-changes"></a>

<a name="release-1-4-0-added"></a>

### Added

- Drop support for Python 3.9 ([#173](https://github.com/gaborbernat/pypi-changes/pull/173)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-3-1"></a>

## 1.3.1 (2024-09-18)

<a name="release-1-3-0"></a>

## 1.3.0 (2024-09-08)

<a name="release-1-3-0-added"></a>

### Added

- Add support for Python 3.13 by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-2-3"></a>

## 1.2.3 (2024-02-26)

<a name="release-1-2-3-fixed"></a>

### Fixed

- Restore the `pypi-changes` console script ([#94](https://github.com/gaborbernat/pypi-changes/pull/94)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-2-2"></a>

## 1.2.2 (2024-02-21)

<a name="release-1-2-1"></a>

## 1.2.1 (2023-06-16)

<a name="release-1-2-1-added"></a>

### Added

- Add Python 3.12 support
  ([37db60f](https://github.com/gaborbernat/pypi-changes/commit/37db60fb716670eb980d0fe90fb7bb5cfb2b784a)) by
  [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-2-0"></a>

## 1.2.0 (2022-06-28)

<a name="release-1-2-0-added"></a>

### Added

- Add JSON output ([#5](https://github.com/gaborbernat/pypi-changes/pull/5)) by [@txels](https://github.com/txels).

<a name="release-1-1-0"></a>

## 1.1.0 (2021-12-09)

<a name="release-1-1-0-added"></a>

### Added

- Add an option to sort results alphabetically ([#7](https://github.com/gaborbernat/pypi-changes/pull/7)) by
  [@prajmus](https://github.com/prajmus).

<a name="release-1-0-2"></a>

## 1.0.2 (2021-11-06)

<a name="release-1-0-2-fixed"></a>

### Fixed

- Improve handling of private index servers such as Artifactory by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-0-1"></a>

## 1.0.1 (2021-11-05)

<a name="release-1-0-1-documentation"></a>

### Documentation

- Improve the README by [@gaborbernat](https://github.com/gaborbernat).

<a name="release-1-0-0"></a>

## 1.0.0 (2021-11-04)

<a name="release-1-0-0-added"></a>

### Added

- Publish the first version by [@gaborbernat](https://github.com/gaborbernat).
