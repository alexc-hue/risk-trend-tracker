# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and version numbers
follow [Semantic Versioning](https://semver.org/).

## [1.3.0] - 2026-12-22

The sample data has no closed risks and four that run through both snapshots, so its figures are
unchanged (score 35.0, exposure 52 to 75). Scores will move for a register that keeps its closed
risks, or that has fewer than three risks open in both the first and latest snapshots.

### Fixed

- Closed and resolved risks no longer count as exposure. A register that keeps its closed rows used
  to carry their last score forward. Adding one closed risk scored 20 to the sample took the latest
  exposure from 75 to 95 and raised the score from 35.0 to 40.0. Keeping or removing a closed row now
  gives the same result, in the exposure totals and in the mitigation averages.
- With no risk open in both the first and latest snapshots, the trend half scored a full 50 however
  much exposure had grown. With fewer than three it now scores a neutral 25, as the mitigation half
  already does when it has nothing to assess, and the report says so.
- `mitigation_effectiveness` raised `TypeError` when no risk had a mitigation due date.
- The trajectory chart drew a risk that had dropped off the register in the same amber as a stable one,
  ending at "Latest snapshot". It now has its own dashed line, and the axis reads "Last recorded".

### Changed

- The README lists one data center practice model, since the second is now archived.

### Added

- Mitigation verdict "Closed", for a risk closed before it was scored again after its due date. It
  isn't counted as assessable.
- `trend_assessable` in the score dictionary, and `MIN_SHARED_RISKS` (3), an assumption you can change.
- README: exposure is a sum of scores, not money.

## [1.2.2] - 2026-12-10

Documentation release: comments and docstrings only. The code's behaviour and every output are
unchanged.

### Changed

- `risk_trajectory_score` has a docstring explaining both halves of the score and which numbers are
  assumptions.
- `apply_chrome()`'s docstring no longer says it sets gridlines, and the `chart_style.py` header no
  longer gives an out-of-date repo count. The chart core test pins the new fingerprint.
- Removed history notes from comments and tidied punctuation and the benchmark's description.

## [1.2.1] - 2026-11-12

Maintenance release. The tool's output is unchanged.

### Changed

- `pytest>=9.0.3` in `requirements-dev.txt` (was `>=7.0`).
- CI runs the tests on Python 3.11, 3.12, 3.13 and 3.14 (was 3.11 and 3.12).
- CI actions are updated (checkout v7.0.1, setup-python v7.1.0, codecov-action v7.1.1) and pinned
  to commit SHAs, not tags.
- README: the list of related repos is the same in all eight repos now. It names the six toolkit
  tools, then the two data center practice models separately.
- README: long dashes replaced with plain punctuation.
- `.gitignore` also covers `.env` files, ruff and coverage caches, build output and editor folders.

## [1.2.0] - 2026-09-28

Performance at larger sizes. Output is unchanged: the console report and report.md are byte-identical to the previous release on the sample data and on generated inputs, and every chart renders pixel-identical on the sample data, so no committed image changed. The only visible difference is on inputs larger than a chart's cap, where the chart now shows a subset and says so in its title.

### Added

- `benchmarks/size_test.py`, a hand-run size test: generates bigger inputs, runs the tool end to end
  and prints run time and peak memory. Not part of CI or the test suite.
- Measured size-test numbers in the README's Limitations section.
- Tests for the chart caps and for the rewritten metrics against the previous implementations.

### Changed

- per_risk_trajectory and mitigation_effectiveness no longer do pandas work per risk. Same frames,
  row for row; tests compare them exactly against the previous versions.
- The trajectory and mitigation charts show at most 30 risks (largest moves, highest pre-mitigation
  exposure). 10,000 risks went from about 3.5 minutes to about 6 seconds.

## [1.1.0] - 2026-09-28

Checks and tests only. The tool's output is unchanged.

### Added

- A test that runs `risk_tracker.py` end to end on the sample data and checks the README's Result block against what it actually prints, so the README can't drift from the code.
- A check that the committed `assets/report.md` is exactly what the script regenerates.
- Regression tests for the missing-value check fixed before 1.0.0: a missing average prints "n/a" for None and pd.NA as well as NaN.
- A test that pins the chart colors and styling shared across all six toolkit repos.
- ruff linting, run locally from `ruff.toml` and as its own CI job.
- CI now tests on Python 3.11 and 3.12, matching the "Python 3.11+" badge.
- `.gitattributes` keeps line endings consistent (LF) on every OS.

## [1.0.0] - 2026-09-13

First tagged release, marking the state of the repo before this changelog started. Risk exposure tracked across snapshots: portfolio trend (churn-controlled), per-risk trajectory and mitigation effectiveness, rolled into a Risk Trajectory Score, with charts and a markdown report. Includes the fixes from code review, a pytest suite and CI.

[1.2.2]: https://github.com/alexc-hue/risk-trend-tracker/compare/v1.2.1...v1.2.2
[1.2.1]: https://github.com/alexc-hue/risk-trend-tracker/compare/v1.2.0...v1.2.1
[1.2.0]: https://github.com/alexc-hue/risk-trend-tracker/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/alexc-hue/risk-trend-tracker/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/alexc-hue/risk-trend-tracker/releases/tag/v1.0.0
