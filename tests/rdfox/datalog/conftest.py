import pytest

from rdfox.conftest import ROOT, create_datastore

pytestmark = [
    pytest.mark.rdfox,
    pytest.mark.datalog,
]

@pytest.fixture(scope="session")
def datastore(rdfox_server, convert_rl_to_ofn):
    return create_datastore(
        ROOT / "datasets" / "test" / "test.nt"
    )