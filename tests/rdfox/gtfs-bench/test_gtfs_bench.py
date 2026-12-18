from rdfox.conftest import IRI, run_query

from conftest import SPARQL_PATH


import pytest

# pytestmark = pytestmark

TEST_CASES = [
    (
        "q2.rq",
        # "stop",
        {
            (f"{IRI}StopLocation/PLAT7",),
            (f"{IRI}StopLocation/ENT1",),
            (f"{IRI}StopLocation/ENT2",),
            (f"{IRI}StopLocation/ENT3",),
            (f"{IRI}StopLocation/ENT4",),
            (f"{IRI}StopLocation/ENT5",),
            (f"{IRI}StopLocation/ENT6",),
            (f"{IRI}StopLocation/NODE1",),
            (f"{IRI}StopLocation/BOARD1",),
        },
    ),
    (
        "gtfs-bench/q3.rq",
        {
            (f"{IRI}StopLocation/ENT1", "Accessible"),
            (f"{IRI}StopLocation/ENT2", "Inaccessible"),
            (f"{IRI}StopLocation/ENT3", "UNDEF"),
            (f"{IRI}StopLocation/ENT4", "UNDEF"),
            (f"{IRI}StopLocation/ENT5", "UNDEF"),
            (f"{IRI}StopLocation/ENT6", "UNDEF"),
        }
    ),
    (
        "gtfs-bench/q4.rq",
        {
            (
                f"{IRI}Agency/A1",
                f"{IRI}Route/R_AERIAL",
            ),
            (
                f"{IRI}Agency/A1",
                f"{IRI}Route/R_BUS",
            ),
            (
                f"{IRI}Agency/A1",
                f"{IRI}Route/R_CABLE",
            ),
            (
                f"{IRI}Agency/A1",
                f"{IRI}Route/R_FERRY",
            ),
            (
                f"{IRI}Agency/A1",
                f"{IRI}Route/R_FUNICULAR",
            ),
            (
                f"{IRI}Agency/A1",
                f"{IRI}Route/R_MONORAIL",
            ),
            (
                f"{IRI}Agency/A1",
                f"{IRI}Route/R_RAIL",
            ),
            (
                f"{IRI}Agency/A1",
                f"{IRI}Route/R_SUBWAY",
            ),
            (
                f"{IRI}Agency/A1",
                f"{IRI}Route/R_TRAM",
            ),
            (
                f"{IRI}Agency/A1",
                f"{IRI}Route/R_TROLLEY",
            ),
        }
    ),
    (
        "gtfs-bench/q5.rq",
        {
            (f"{IRI}CalendarDateService/DAILY_20260831", "20260831"),
            (f"{IRI}CalendarDateService/SAT_20261225", "20261225"),
        }
    ),
    (
        "gtfs-bench/q6.rq",
        {
            (f"{IRI}Agency/A1", "10"),
        }
    ),
    (
        "gtfs-bench/q7.rq",
        set()
    ),
]

def extract_rows(results):

    variables = results["head"]["vars"]

    return {
        tuple(
            binding.get(var, {}).get("value", "UNDEF")
            for var in variables
        )
        for binding in results["results"]["bindings"]
    }


# @pytest.mark.parametrize(
#     "query_file,expected",
#     TEST_CASES
# )
# def test_queries(datastore, query_file, expected):
#
#     results = run_query(
#         SPARQL_PATH / query_file
#     )
#
#     actual = extract_rows(results)
#
#     assert actual == expected