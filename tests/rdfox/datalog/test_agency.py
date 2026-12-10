from rdfox.conftest import IRI, run_query, SPARQL_PATH

from conftest import pytestmark

import pytest

pytestmark = pytestmark


TEST_CASES = [
    (
        "agency/q1.rq",
        "agency",
        {
            f"{IRI}Agency/A1",
        },
    ),
    (
        "agency/q2.rq",
        "agency",
        {
            f"{IRI}Agency/A2",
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