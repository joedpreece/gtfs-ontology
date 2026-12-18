import logging
from pathlib import Path

import pytest
import requests

logger = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parents[2]
RDFOX = "http://localhost:12110"
DATASTORE = "gtfs"
IRI = "https://transit.ac.uk/graphs/gtfs/"
SPARQL_PATH = ROOT / "tests" / "rdfox" / "datalog" / "sparql"
DATA_PATH = ROOT / "tests" / "rdfox" / "datalog" / "dataset"

# pytestmark = [
#     pytest.mark.rdfox
# ]

import subprocess
import time

IMAGE = "obolibrary/robot:v1.9.8"

@pytest.fixture(scope="session", autouse=True)
def ensure_image():

    logger.info("Checking Docker image...")

    result = subprocess.run(
        ["docker", "image", "inspect", IMAGE],
        capture_output=True,
    )

    if result.returncode != 0:
        logger.info("Pulling Docker image...")
        subprocess.run(
            ["docker", "pull", IMAGE],
            check=True,
        )

@pytest.fixture(scope="session")
def convert_rl_to_ofn(ensure_image):

    logger.info("Converting RL ontology to OFN format...")
    ofn = ROOT / "artefacts" / "ontologies" / "gtfs-rl.owl.ofn"

    subprocess.run(
        [
            "docker",
            "run",
            "--rm",
            "-v",
            f"{ROOT}:/data",
            "-w",
            "/data",
            IMAGE,
            "robot",
            "convert",
            "--input",
            "/data/artefacts/ontologies/gtfs-rl.owl.ttl",
            "--format",
            "ofn",
            "--output",
            f"/data/artefacts/ontologies/gtfs-rl.owl.ofn",
        ],
        check=True,
    )

    try:
        yield ofn
    finally:
        logger.info("Removing temporary OFN file...")
        ofn.unlink(missing_ok=True)


@pytest.fixture(scope="session", autouse=True)
def rdfox_server():

    # Start RDFox
    logger.info("Starting RDFOX server...")
    rdfox = subprocess.Popen(
        [
            "RDFox",
            "sandbox",
        ],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )

    try:

        logger.info("Starting RDFox endpoint...")

        # Start endpoint
        rdfox.stdin.write("endpoint start\n")
        rdfox.stdin.flush()

        # Give endpoint a moment to come up
        time.sleep(2)

        yield rdfox

    finally:
        # Stop endpoint cleanly

        # input(
        #     "\nRDFox is still running.\n"
        #     "Open the RDFox console and explore as needed.\n"
        #     "Press Enter when you are ready to shut down RDFox..."
        # )

        try:

            logger.info("Stopping RDFox endpoint...")

            rdfox.stdin.write("endpoint stop\n")
            rdfox.stdin.flush()
        except Exception:
            pass

        logger.info("Terminating RDFox server...")
        rdfox.terminate()

        try:
            rdfox.wait(timeout=10)
        except subprocess.TimeoutExpired:
            rdfox.kill()


@pytest.fixture(scope="session")
def graph_file():
    return ROOT / "datasets" / "test" / "test.nt"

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



def create_datastore(graph_file):

    logger.info("Deleting existing datastores...")
    # Delete datastore if present
    requests.delete(f"{RDFOX}/datastores/{DATASTORE}")

    # Create datastore
    logger.info("Creating new datastores...")
    response = requests.post(
        f"{RDFOX}/datastores/{DATASTORE}"
    )
    assert_response_ok(response, "Failed to create datastore.")

    logger.info("Loading OWL RL ontology...")
    # Load ontology
    upload_content(
        ROOT / "artefacts" / "ontologies" / "gtfs-rl.owl.ofn",
        update_prefixes=True,
    )

    logger.info("Loading test triples...")
    # Load data
    upload_content(
        graph_file,
        update_prefixes=True,
    )

    # Load rules
    logger.info("Loading rdfox rules...")
    upload_content(
        ROOT / "artefacts" / "datalog" / "agency.dlog"
    )

    upload_content(
        ROOT / "artefacts" / "datalog" / "stops.dlog"
    )

    upload_content(
        ROOT / "artefacts" / "datalog" / "routes.dlog"
    )

    upload_content(
        ROOT / "artefacts" / "datalog" / "trips.dlog"
    )

    upload_content(
        ROOT / "artefacts" / "datalog" / "stop_times.dlog"
    )

    upload_content(
        ROOT / "artefacts" / "datalog" / "services.dlog"
    )

    return DATASTORE
#
#
# @pytest.fixture(scope="session")
# def datastore(rdfox_server, convert_rl_to_ofn, graph_file):
#
#     logger.info("Deleting existing datastores...")
#     # Delete datastore if present
#     requests.delete(f"{RDFOX}/datastores/{DATASTORE}")
#
#     # Create datastore
#     logger.info("Creating new datastores...")
#     response = requests.post(
#         f"{RDFOX}/datastores/{DATASTORE}"
#     )
#     assert_response_ok(response, "Failed to create datastore.")
#
#     logger.info("Loading OWL RL ontology...")
#     # Load ontology
#     upload_content(
#         ROOT / "artefacts" / "ontologies" / "gtfs-rl.owl.ofn",
#         update_prefixes=True,
#     )
#
#     logger.info("Loading test triples...")
#     # Load data
#     upload_content(
#         graph_file,
#         update_prefixes=True,
#     )
#
#     # Load rules
#     logger.info("Loading rdfox rules...")
#     upload_content(
#         ROOT / "artefacts" / "datalog" / "agency.dlog"
#     )
#
#     upload_content(
#         ROOT / "artefacts" / "datalog" / "stops.dlog"
#     )
#
#     upload_content(
#         ROOT / "artefacts" / "datalog" / "routes.dlog"
#     )
#
#     upload_content(
#         ROOT / "artefacts" / "datalog" / "trips.dlog"
#     )
#
#     upload_content(
#         ROOT / "artefacts" / "datalog" / "stop_times.dlog"
#     )
#
#     upload_content(
#         ROOT / "artefacts" / "datalog" / "services.dlog"
#     )
#
#     return DATASTORE