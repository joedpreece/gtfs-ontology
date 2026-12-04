from pathlib import Path

import pytest
import requests

PROJECT_ROOT = Path(__file__).parent.parent.parent

RDFOX = "http://localhost:12110"
DATASTORE = "gtfs"
IRI = "https://transit.ac.uk/graphs/gtfs/"
SPARQL_PATH = Path(__file__).parent / "sparql"


def assert_response_ok(response, message):
    if not response.ok:
        raise RuntimeError(
            f"{message}\n"
            f"Status received={response.status_code}\n"
            f"{response.text}"
        )

def update_prefixes():

    prefixes = f"""
    @prefix test: <{IRI}> .
    @prefix gtfs: <https://transit.ac.uk/ontologies/gtfs#> .
    """

    response = requests.put(
        f"{RDFOX}/datastores/{DATASTORE}/prefixes",
        data=prefixes,
        # params=params,
        headers={
            "Content-Type": "text/turtle"
        }
    )

    assert_response_ok(response, "Failed to upload prefixes.")


def upload_content(path: Path, update_prefixes: bool = False):
    with open(path, "rb") as f:

        if update_prefixes:
            param = "add-content-update-prefixes"
        else:
            param = "add-content"

        payload = {"operation": param}
        response = requests.patch(
            f"{RDFOX}/datastores/{DATASTORE}/content",
            data=f,
            params=payload,
        )

    assert_response_ok(response, f"Failed to upload {path.name}")

def run_query(query_file: Path):

    query = query_file.read_text()

    response = requests.get(
        url=f"{RDFOX}/datastores/{DATASTORE}/sparql",
        params={"query": query},
        headers={
            "Accept": "application/sparql-results+json"
        },
    )

    response.raise_for_status()

    return response.json()


@pytest.fixture(scope="session")
def datastore():
    # Delete datastore if present
    requests.delete(f"{RDFOX}/datastores/{DATASTORE}")

    # Create datastore
    response = requests.post(
        f"{RDFOX}/datastores/{DATASTORE}"
    )
    assert_response_ok(response, "Failed to create datastore.")

    # update_prefixes()

    # Load ontology
    upload_content(
        PROJECT_ROOT / "artefacts" / "ontologies" / "gtfs-rl.owl.ofn",
        update_prefixes=True,
    )

    # Load data
    upload_content(
        PROJECT_ROOT / "artefacts" / "graphs" / "test.nt",
        update_prefixes=True,
    )

    # Load rules
    upload_content(
        PROJECT_ROOT / "artefacts" / "datalog" / "agency.dlog"
    )

    upload_content(
        PROJECT_ROOT / "artefacts" / "datalog" / "stops.dlog"
    )

    upload_content(
        PROJECT_ROOT / "artefacts" / "datalog" / "routes.dlog"
    )

    upload_content(
        PROJECT_ROOT / "artefacts" / "datalog" / "trips.dlog"
    )

    upload_content(
        PROJECT_ROOT / "artefacts" / "datalog" / "stop_times.dlog"
    )

    upload_content(
        PROJECT_ROOT / "artefacts" / "datalog" / "services.dlog"
    )

    return DATASTORE