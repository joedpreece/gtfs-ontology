# Ontology Testing

This directory contains the automated test suite for validating
the GTFS ontologies and their associated Datalog rules.

The tests are implemented using [pytest](https://docs.pytest.org/)
and cover:

- **OWL profile conformance:** Verification that the generated
  ontologies conform to their respective OWL 2 DL and OWL 2 RL profiles.
- **Ontology consistency:** Checks for logical consistency of the
  generated ontologies.
- **Datalog rules:** Validation of the expected behaviour of the
  Datalog rules using RDFox.

## Prerequisites

The following dependencies are required:

## Prerequisites

- **[Python 3.14 or higher](https://www.python.org/downloads/)** With pytest and the project's Python dependencies installed, see [README.md](../src/gtfs_ontology/README.md).
- **[Docker](https://docs.docker.com/engine/install/)** Required for containerised components of the testing
  environment.
- **[RDFox](https://www.oxfordsemantic.tech/download)** Required for RDFox-based tests, including Datalog rule evaluation and GTFS-Bench queries. **RDFox must be installed and its endpoint started before running tests that depend on it.**

## Running Tests

Tests can be executed from the repository root using pytest.

### Run All Tests

```bash
pytest
```

### OWL Profile Checks

Verify that the ontologies conform to their respective OWL profiles.

```bash
pytest -m profile
```

### Ontology Consistency Checks

Check the logical consistency of the generated ontologies.

```bash
pytest -m consistency
```

### Datalog Rule Tests

Run tests validating the expected behaviour of the Datalog rules.

```bash
pytest -m datalog
```

## Test Selection

Tests are organised using pytest markers, allowing individual
categories to be executed independently.

Multiple markers can also be combined using pytest expressions.
For example, to run profile and consistency checks:

```bash
pytest -m "profile or consistency"
```

To exclude RDFox-dependent tests:

```bash
pytest -m "not rdfox"
```

**Note:** Excluding RDFox-dependent tests using this command
assumes that all tests requiring RDFox are marked with `rdfox`.