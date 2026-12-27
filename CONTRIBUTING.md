# Contributing

Use Python 3.11 or newer. From a fresh checkout:

```console
python -m pip install -e .
python -m unittest discover -s tests -v
```

Findings and renderers must remain deterministic across repeated equivalent runs. New or changed checks need independently authored neutral fixtures, explicit expected results, and failure-policy coverage. Do not contribute generated or private fixtures, copied proprietary structures, or repository-specific presets.

Keep the tool read-only and configuration-driven. A feature-specific dependency needs a concrete justification, narrow scope, and tests. Avoid frameworks when the standard library or current dependencies are sufficient.

## Reporting a portability or scan issue

Include the public revision if available, Python and OS versions, the
smallest neutral file layout and configuration, the command, the expected
and actual exit codes, and the relevant finding fields. Describe which
single change makes the issue disappear. Redact local paths and private
data. For sensitive reports follow the [security policy](SECURITY.md).

Check the [compatibility policy](docs/compatibility.md) for interface changes.
For packaging changes, run the [distribution checks](docs/distribution.md).
