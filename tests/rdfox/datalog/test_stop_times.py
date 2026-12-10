import pytest

from rdfox.conftest import IRI, run_query, SPARQL_PATH

from conftest import pytestmark

pytestmark = pytestmark

TEST_CASES = [
    (
        "stop_times/q1.rq",
        "st",
        {
            f"{IRI}StopTime/T1_1",
            f"{IRI}StopTime/T2_1",
            f"{IRI}StopTime/T3_1",
            f"{IRI}StopTime/T4_1",
            f"{IRI}StopTime/T6_1",
        },
    ),
    (
        "stop_times/q2.rq",
        "st",
        {
            f"{IRI}StopTime/T5_1",
        },
    ),
    (
        "stop_times/q3.rq",
        "st",
        {
            f"{IRI}StopTime/T1_1",
        },
    ),
    (
        "stop_times/q4.rq",
        "st",
        {
            f"{IRI}StopTime/T2_1",
        },
    ),
    (
        "stop_times/q5.rq",
        "st",
        {
            f"{IRI}StopTime/T3_1",
        },
    ),
    (
        "stop_times/q6.rq",
        "st",
        {
            f"{IRI}StopTime/T4_1",
        },
    ),
    (
        "stop_times/q7.rq",
        "st",
        {
            f"{IRI}StopTime/T1_1",
        },
    ),
    (
        "stop_times/q8.rq",
        "st",
        {
            f"{IRI}StopTime/T2_1",
        },
    ),
    (
        "stop_times/q9.rq",
        "st",
        {
            f"{IRI}StopTime/T3_1",
        },
    ),
    (
        "stop_times/q10.rq",
        "st",
        {
            f"{IRI}StopTime/T4_1",
        },
    ),
    (
        "stop_times/q11.rq",
        "st",
        {
            f"{IRI}StopTime/T1_1",
        },
    ),
    (
        "stop_times/q12.rq",
        "st",
        {
            f"{IRI}StopTime/T2_1",
            f"{IRI}StopTime/T5_1",
            f"{IRI}StopTime/T6_1",
        },
    ),
    (
        "stop_times/q13.rq",
        "st",
        {
            f"{IRI}StopTime/T3_1",
        },
    ),
    (
        "stop_times/q14.rq",
        "st",
        {
            f"{IRI}StopTime/T4_1",
        },
    ),
    (
        "stop_times/q15.rq",
        "st",
        {
            f"{IRI}StopTime/T1_1",
        },
    ),
    (
        "stop_times/q16.rq",
        "st",
        {
            f"{IRI}StopTime/T2_1",
            f"{IRI}StopTime/T5_1",
            f"{IRI}StopTime/T6_1",
        },
    ),
    (
        "stop_times/q17.rq",
        "st",
        {
            f"{IRI}StopTime/T3_1",
        },
    ),
    (
        "stop_times/q18.rq",
        "st",
        {
            f"{IRI}StopTime/T4_1",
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