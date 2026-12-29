# Verifying a distribution

Use a clean checkout of the revision under review. With Python 3.12 and a
fresh virtual environment, run these commands from the repository root.

```console
python -m pip install build
python scripts/verify_dist.py
```

The verifier builds a source archive (sdist) and a wheel from that archive
in temporary storage. It installs each artifact in its own virtual
environment, runs `pip check`, and runs the tests shipped in the sdist
against each installation. It then calls each installed `conformrepo` command
from outside the checkout. The Quickstart must pass with exit 0. Adding
a broken link to a temporary copy must produce `REFERENCE_TARGET_MISSING`
and exit 1. Any failed check stops verification.

The verifier downloads build and runtime dependencies unless pip has been
configured with a local wheelhouse. It does not upload artifacts or change
the project version. The audit CLI itself needs no package index.

## Distribution decision

Keep source installs for now. A PyPI wheel would let CI users install a
pinned version without cloning the project or building from source. Users
would still need their own configuration and schemas. The current examples
ship in the source archive, outside the installed runtime package.

Revisit PyPI when a downstream installation or upgrade is blocked by the
checkout workflow. Before publishing, check the project name and publishing
permissions, review the exact artifacts, agree on release ownership and
recovery, and document installation for users without a checkout. Passing
the verifier alone does not initiate a release.

## Before proposing a release

- Link a reproducible use case or fix to the proposed version.
- Check the [compatibility policy](compatibility.md), update the changelog
  and give migration steps for changes that can break consumers.
- Check version agreement between the project metadata and package.
- Review the cross-platform test results and verify both distributions.
- Keep publication and tagging as separate maintainer decisions.
