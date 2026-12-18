# GTFS Ontology Source Code

This directory contains the Python source code used to generate the GTFS ontologies and RML mappings from scratch.

The ontologies are constructed programmatically using [Owlready2](https://owlready2.readthedocs.io/), providing a reproducible approach to ontology development and maintenance.

The source code generates:
- **OWL 2 DL ontology:** The expressive representation of the GTFS
  specification.
- **OWL 2 RL ontology:** A representation designed for rule-based
  reasoning.
- **RML mappings:** Mappings for transforming GTFS Schedule data into
  RDF conforming to the developed ontologies.

Generated outputs are stored in the [`artefacts/`](../../artefacts) directory.

## Prerequisites

- Python 3.14 or above.
- pip for Python package management.

## Installation

From the repository root, install the project and its dependencies:

```bash
pip install -e .
```

This installs the package in editable mode, allowing modifications to the source code without requiring reinstallation.

## Reproducibility

The ontologies and RML mappings are generated programmatically, rather than maintained as manually edited artefacts.

This approach supports reproducibility, consistency between generated representations, and ongoing maintenance of the GTFS ontology.

The generated ontologies can be validated using the automated test suite provided in [`tests/`](../../tests).