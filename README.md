# A GTFS Ontology

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20082554.svg)](https://doi.org/10.5281/zenodo.20082554)

This repository contains the ontology artefacts, source code, documentation, supplementary analyses, and tests associated with the development and evaluation of the GTFS ontologies.

- **[`artefacts/`](artefacts/)** Generated artefacts, including the OWL 2 DL and OWL 2 RL ontologies, Datalog rules, and RML mappings for transforming GTFS data into RDF.
- **[`docs/`](docs/)** HTML documentation of the OWL 2 DL ontology, generated using WIDOCO. Includes a shell script for regenerating the documentation.
- **[`src/gtfs_ontology/`](src/gtfs_ontology/)** Python source code for generating the OWL 2 DL and OWL 2 RL ontologies and RML mappings, using Owlready2 and associated libraries.
- **[`supplements/`](supplements/)** Supplementary research materials, including an analysis of existing GTFS ontologies and atomic decomposition analyses of the developed ontology profiles.
- **[`tests/`](tests/)** Automated tests implemented using pytest, covering ontology consistency, OWL profile conformance, and validation of the Datalog rules.
