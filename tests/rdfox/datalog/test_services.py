import pytest

from rdfox.conftest import IRI, run_query, SPARQL_PATH

from conftest import pytestmark

pytestmark = pytestmark

TEST_CASES = [
    (
        "services/q1.rq",
        "s",
        {
            f"{IRI}CalendarService/WKD",
            f"{IRI}CalendarService/DAILY",
        },
    ),
    (
        "services/q2.rq",
        "s",
        {
            f"{IRI}CalendarService/WKD",
            f"{IRI}CalendarService/DAILY",
            f"{IRI}CalendarService/TTH",
        },
    ),
    (
        "services/q3.rq",
        "s",
        {
            f"{IRI}CalendarService/WKD",
            f"{IRI}CalendarService/DAILY",
        },
    ),
    (
        "services/q4.rq",
        "s",
        {
            f"{IRI}CalendarService/WKD",
            f"{IRI}CalendarService/DAILY",
            f"{IRI}CalendarService/TTH",
        },
    ),
    (
        "services/q5.rq",
        "s",
        {
            f"{IRI}CalendarService/WKD",
            f"{IRI}CalendarService/DAILY",
        },
    ),
    (
        "services/q6.rq",
        "s",
        {
            f"{IRI}CalendarService/SAT",
            f"{IRI}CalendarService/DAILY",
        },
    ),
    (
        "services/q7.rq",
        "s",
        {
            f"{IRI}CalendarService/SUN",
            f"{IRI}CalendarService/DAILY",
        },
    ),
    (
        "services/q8.rq",
        "s",
        {
            f"{IRI}CalendarDateService/WKD_20260704",
            f"{IRI}CalendarDateService/SAT_20261225",
            f"{IRI}CalendarDateService/DAILY_20260831",
        },
    ),
    (
        "services/q9.rq",
        "s",
        {
            f"{IRI}CalendarDateService/WKD_20261225",
            f"{IRI}CalendarDateService/SUN_20260101",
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