# Compatibility before 1.0

A release line is one minor series, for example `0.1.x`. Pin an exact release
for reproducible CI. Review the [changelog](../CHANGELOG.md) before upgrading.

## Within a release line

| Surface | What consumers can rely on |
| --- | --- |
| CLI | `conformrepo check --config PATH` and the [exit codes](../README.md#exit-codes) keep their meanings. |
| Configuration | Valid [documented keys](configuration.md), value types, defaults and resolution rules for `configuration_version: "0.1"` stay supported. |
| Findings | Existing codes retain their meaning and remain usable in `severity_mapping`. The required fields are `check_id`, `code`, `severity` and `message`. Consumers must handle absent `discovered_path`, `line`, `column` and `details`. |
| JSON | Version `"0.1"` reports retain `result_format_version`, `discovered_paths`, `findings`, `outcome` and `exit_code` with their current types and meanings. Check the format version before parsing. |
| Output order | For the same inputs, tool version, dependencies and environment, repeated runs produce the same ordered findings in JSON and text. Use JSON for automation. |
| Python | The 0.1 line keeps Python 3.11 as its minimum. CI tests 3.11, 3.12 and 3.13 on Linux and 3.12 on Windows and macOS. Newer interpreters may work ahead of CI coverage. |

Patch releases may add optional fields or opt-in checks. Allow unknown fields
and finding codes. Human-readable messages, text layout, help, diagnostic
details and internal Python APIs can change. A bug fix can expose a previously
missed finding or remove a false positive, changing the exit status for a
particular input. The changelog will flag changes that can affect CI.

An exit of 0 can include warnings. Check the process status first. Configuration
and tool errors (2 and 3) may only produce a diagnostic on stderr.

## Moving to another minor line

A new minor line can change any of these interfaces, including the minimum
Python version. Breaking changes will be labeled **Breaking changes** in the
changelog and release notes with the affected surface, old and new behavior
and a migration example or action. Incompatible configuration or JSON shape
changes also get a new configuration or result format version, respectively.
Package versions and the two format versions advance independently.

Before 1.0 there is no guaranteed deprecation window or backport period.
An urgent safety fix may tighten input acceptance within a patch release.
We will document that exception and how to update affected inputs. See the
[security policy](../SECURITY.md) for supported fixes.
