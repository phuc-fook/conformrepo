# When a link points to an existing file outside the scan

ConformRepo checks local links against the set of discovered paths. A
`REFERENCE_TARGET_MISSING` finding can mean the target exists but the scan
excludes it. Check directory exclusions and suffixes before editing a link.

## Reproduce with two public snapshots

Use the source archives of [ConformRepo at f19fea9](https://github.com/phuc-fook/conformrepo/tree/f19fea9f10cdd7ffb72238f5a32dade120c1f128)
and [Declared Coherence at 5f770bf](https://github.com/phuc-fook/declared-coherence/tree/5f770bf9c69b47214a087dae5c5c270024104a5a).
Extract them as sibling folders named `conformrepo` and `declared-coherence`
without Git metadata or virtual environments. Save this configuration as
`check.yaml` beside them and run `conformrepo check --config check.yaml`.

```yaml
configuration_version: "0.1"
repository:
  root: conformrepo
  include_roots: ["."]
  exclude_roots: [docs]
  suffixes: [.md]
reference_bindings:
  - id: readme
    select: README.md
    extractor: markdown-link
    relative_mode: by-syntax
```

1. The first run exits 1 with a missing target for `docs/configuration.md`.
   Change `exclude_roots` to `[]` and rerun. The same README passes with exit 0.
2. Keep the empty exclusions and change `root` to `declared-coherence`. The
   command exits 1 for `LICENSE` and `examples/declared_relationships.py`.
   Change `suffixes` to `[.md, .py, ""]` and rerun. Both links now pass with
   exit 0. The empty string includes extensionless files.

The selector limits which documents supply links. The scan settings also
determine which files can be targets. Scanned files must be UTF-8 text.
Review the scope before adding suffixes in a tree containing binary files.

These are maintainer reproductions using public source trees. They describe
the current behavior. The [regression tests](../tests/test_reference_scope.py)
use small independent examples and require no network access.
