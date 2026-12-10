import pytest

from rdfox.conftest import IRI, run_query, SPARQL_PATH

from conftest import pytestmark

# from conftest import IRI, SPARQL_PATH, run_query, pytestmark

pytestmark = pytestmark

TEST_CASES = [
    (
        "trips/q1.rq",
        "t",
        {
            f"{IRI}Trip/T1",
            f"{IRI}Trip/T3",
            f"{IRI}Trip/T5",
            f"{IRI}Trip/T7",
        },
    ),
    (
        "trips/q2.rq",
        "t",
        {
            f"{IRI}Trip/T2",
            f"{IRI}Trip/T4",
            f"{IRI}Trip/T6",
        },
    ),
    (
        "trips/q3.rq",
        "t",
        {
            f"{IRI}Trip/T1",
            f"{IRI}Trip/T3",
            f"{IRI}Trip/T5",
        },
    ),
    (
        "trips/q4.rq",
        "t",
        {
            f"{IRI}Trip/T2",
            f"{IRI}Trip/T4",
            f"{IRI}Trip/T6",
        },
    ),
    (
        "trips/q5.rq",
        "t",
        {
            f"{IRI}Trip/T1",
            f"{IRI}Trip/T4",
            f"{IRI}Trip/T5",
        },
    ),
    (
        "trips/q6.rq",
        "t",
        {
            f"{IRI}Trip/T2",
            f"{IRI}Trip/T3",
            f"{IRI}Trip/T6",
        },
    ),
    (
        "trips/q7.rq",
        "t",
        {
            f"{IRI}Trip/T1",
            f"{IRI}Trip/T3",
            f"{IRI}Trip/T6",
        },
    ),
    (
        "trips/q8.rq",
        "t",
        {
            f"{IRI}Trip/T2",
            f"{IRI}Trip/T4",
            f"{IRI}Trip/T5",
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