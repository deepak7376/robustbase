# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

`robustbase` is a small, pure-Python PyPI library of robust statistical estimators (Qn, Sn, MAD, IQR, covComed). It is modeled on the R `robustbase` package: function names, parameter names, default constants, and expected values mirror R's, so R's output is the reference for correctness.

## Commands

```sh
pip install -r requirements.txt -r dev-requirements.txt   # note: README wrongly says requirements-dev.txt

PYTHONPATH=$PWD pytest tests/                              # what CI runs (Python 3.10–3.13)
PYTHONPATH=$PWD pytest tests/test_Qn.py::test_Qn           # single test
pytest --cov=robustbase --cov-report=term-missing          # coverage, as in tox
flake8 robustbase tests setup.py                           # lint, max-line-length 88 (tox.ini); CI enforces it
tox                                                        # py310–py313 + flake8
```

## Architecture

- `robustbase/stats/` — the public estimators, one function per module, re-exported in `robustbase/stats/__init__.py`. The public import path is `from robustbase.stats import Qn` (v3.0.0 moved everything here). `robustbase/__init__.py` is empty, so `from robustbase import Qn` does not work; `tests/test_import.py` asserts the `robustbase.stats` path.
- `robustbase/utils/` — helpers (`median` with R-style low/high median, `mean`). `stats/mad.py` depends on `utils.median`.
- Univariate estimators take a list/array `x` and use the R-style signature `(x, constant=..., finite_corr=True)`; finite-sample bias correction factors are hardcoded tables/formulas (e.g. `bias_corr` in `Qn.py`) copied from R.
- `covComed` is the only multivariate estimator: takes an `(n, p)` matrix and returns a `CovComedResult` namedtuple `(cov, center, weights)`. Only the `"01.original"` weight function is implemented; anything else raises `ValueError`. Note `control` dict is overwritten by the keyword args, not the other way round.
- Tests assert exact float equality against R-derived values (e.g. `tests/test_Qn.py`), so numerical changes to an estimator will break them.

## Versioning & release

- `setup.py` derives the version from `git describe --tags` at build time and writes it to `VERSION`; building requires a git checkout with a tag (it asserts the result contains `.` and no `-`). `robustbase/version.py` reads `__version__` from the installed package metadata (`"unknown"` when not installed), so never hardcode a version there; the git tag is the only source.
- Publishing to PyPI happens via `.github/workflows/python-publish.yaml` when a GitHub release is published: it runs tests, fails if the built files' version differs from the release tag (minus any leading `v`), then uploads via PyPI Trusted Publishing (no API token) from the `pypi` environment. When adding a dependency, update `requirements.txt` **and** `install_requires` in `setup.py`.
- When adding an estimator, also export it in `stats/__init__.py` and add a usage example to `README.md`.
