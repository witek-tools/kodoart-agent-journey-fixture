# KodoArt Agent Journey Fixture

This public repository is a deliberately small, non-sensitive fixture for
KodoArt client and GitHub integration certification. It contains a Python
pricing domain and service, a TypeScript presentation adapter, executable tests,
and versioned scenario definitions.

The fixture has no third-party runtime or test dependencies and contains no
credentials. It is not an application deployment target.

## Verify the fixture

```sh
PYTHONPATH=src python3 -m unittest discover -s tests -v
node --experimental-strip-types --test presentation/*.test.ts
```

## Immutable scenarios

The common baseline is tagged `agent-journey-base/v1`. Each expected change is
published as an immutable versioned tag and a fetchable `scenarios/*-v1`
branch. The drift lane has two sibling branches from the same base so an agent
can observe a real overlapping baseline advance before editing.

Certification may create and delete branches only under `kodoart-cert/`.
No certification flow may mutate `main`, `scenarios/*`, or the versioned tags.

See [GOVERNANCE.md](GOVERNANCE.md) for the stable business rule and
[scenarios/README.md](scenarios/README.md) for the exact lane definitions.
