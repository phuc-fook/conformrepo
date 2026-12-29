# Changelog

This project is pre-1.0. See the [compatibility policy](docs/compatibility.md).

## Unreleased

- Document compatibility expectations for the CLI, configuration, reports and supported Python versions.
- Include the Quickstart, documentation and test corpus in the source distribution.
- Verify the installed CLI and test suite against both wheel and source installs.
- Require setuptools 77.0.3 or newer at build time for the existing license metadata.
- Document and test how exclusions and suffixes affect Markdown link targets.

## 0.1.0 - 2026-08-30

- Improve cross-platform CI portability without changing product behavior.
- Initial read-only required-path, local-schema, and Markdown-reference checks.
- Deterministic JSON and text reporting with configurable severity and exit policy.
- Exact lexical path handling and no-follow scanning.
- Fail-closed configuration validation and local-only schema-resource policy.
- Report-output isolation with lexical and physical symlink containment guards.
- Self-contained neutral test corpus and cross-platform CI coverage.
