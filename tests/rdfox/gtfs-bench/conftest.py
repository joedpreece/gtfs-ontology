from pathlib import Path

import pytest

from rdfox.conftest import ROOT, create_datastore

SPARQL_PATH = Path(__file__).parent / "sparql"

# pytestmark = [
#     pytest.mark.rdfox,
#     pytest.mark.gtfs_bench,
# ]

@pytest.fixture(scope="session")
def datastore(rdfox_server, convert_rl_to_ofn):
    return create_datastore(
        ROOT / "tests" / "rdfox" / "gtfs-bench" / "datasets" / "madrid.nt"
    )