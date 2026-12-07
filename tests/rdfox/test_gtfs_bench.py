from conftest import IRI, run_query, SPARQL_PATH, pytestmark

import pytest

pytestmark = pytestmark

TEST_CASES = [
    (
        "gtfs-bench/q2.rq",
        "stop",
        {
            f"{IRI}StopLocation/PLAT7",
            f"{IRI}StopLocation/ENT1",
            f"{IRI}StopLocation/ENT2",
            f"{IRI}StopLocation/ENT3",
            f"{IRI}StopLocation/ENT4",
            f"{IRI}StopLocation/ENT5",
            f"{IRI}StopLocation/ENT6",
            f"{IRI}StopLocation/NODE1",
            f"{IRI}StopLocation/BOARD1",
        },
    ),
]

@pytest.mark.parametrize(
    "query_file,var_name,expected",
    TEST_CASES
)
def test_queries(
    datastore,
    query_file,
    var_name,
    expected,
):
    results = run_query(
        SPARQL_PATH / query_file
    )

    actual = {
        binding[var_name]["value"]
        for binding in results["results"]["bindings"]
    }

    assert actual == expected