# tests/conftest.py
import logging

import pytest


logger = logging.getLogger("gtfs_ontology.tests")

@pytest.fixture(scope="session", autouse=True)
def build_artefacts(request):

    from gtfs_ontology.ontologies.dl import build_dl_ontology

    # Build DL ontology first
    logger.info("Building OWL DL artefact...")
    build_dl_ontology()

    # Import only after DL has been built
    from gtfs_ontology.ontologies.rl import build_rl_ontology

    # Build RL ontology
    logger.info("Building OWL RL artefact...")
    build_rl_ontology()

    from gtfs_ontology.mappings import (
        build_agency_mapping,
        build_stop_mapping,
        build_route_mapping,
        build_trips_mapping,
        build_stop_time_mapping,
        build_calendar_service_mapping,
        build_calendar_date_service_mapping,
    )

    # Build mappings
    logger.info("Building RML artefacts...")
    build_agency_mapping()
    build_stop_mapping()
    build_route_mapping()
    build_trips_mapping()
    build_stop_time_mapping()
    build_calendar_service_mapping()
    build_calendar_date_service_mapping()