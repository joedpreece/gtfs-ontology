import pytest

from conftest import IRI, SPARQL_PATH, run_query

# def test_parentless_stops(datastore):
#
#     results = run_query(
#         TESTS / "stops" / "q1.rq"
#     )
#
#     values = extract_values(results, "s")
#
#     assert values == {
#         f"{IRI}StopLocation/STOP1",
#         f"{IRI}StopLocation/STOP2",
#         f"{IRI}StopLocation/STA1",
#         f"{IRI}StopLocation/STA2",
#         f"{IRI}StopLocation/STA3",
#     }

TEST_CASES = [
    (
        "stops/q1.rq",
        "s",
        {
            f"{IRI}StopLocation/STOP1",
            f"{IRI}StopLocation/STOP2",
            f"{IRI}StopLocation/STA1",
            f"{IRI}StopLocation/STA2",
            f"{IRI}StopLocation/STA3",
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