import pytest

from conftest import IRI, SPARQL_PATH, run_query

# TEST_CASES = [
#     (
#         "stops/q1.rq",
#         "s",
#         {
#             f"{IRI}StopLocation/STOP1",
#             f"{IRI}StopLocation/STOP2",
#             f"{IRI}StopLocation/STA1",
#             f"{IRI}StopLocation/STA2",
#             f"{IRI}StopLocation/STA3",
#         },
#     ),
#     (
#         "stops/q2.rq",
#         "s",
#         {
#             f"{IRI}StopLocation/PLAT1",
#             f"{IRI}StopLocation/PLAT2",
#             f"{IRI}StopLocation/PLAT3",
#             f"{IRI}StopLocation/PLAT4",
#             f"{IRI}StopLocation/PLAT5",
#             f"{IRI}StopLocation/PLAT6",
#             f"{IRI}StopLocation/PLAT7",
#             f"{IRI}StopLocation/ENT1",
#             f"{IRI}StopLocation/ENT2",
#             f"{IRI}StopLocation/ENT3",
#             f"{IRI}StopLocation/ENT4",
#             f"{IRI}StopLocation/ENT5",
#             f"{IRI}StopLocation/ENT6",
#             f"{IRI}StopLocation/NODE1",
#             f"{IRI}StopLocation/BOARD1",
#         },
#     ),
#     (
#         "stops/q3.rq",
#         "s",
#         {
#             f"{IRI}StopLocation/STA1",
#             f"{IRI}StopLocation/STA2",
#             f"{IRI}StopLocation/STA3",
#         },
#     ),
#     (
#         "stops/q4.rq",
#         "s",
#         {
#             f"{IRI}StopLocation/STOP1",
#             f"{IRI}StopLocation/STOP2",
#         },
#     ),
# ]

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
f"{IRI}StopLocation/STA3",
        },
    ),
    (
        "stops/q2.rq",
        "s",
        {
            f"{IRI}StopLocation/PLAT1",
            f"{IRI}StopLocation/PLAT2",
            f"{IRI}StopLocation/PLAT3",
            f"{IRI}StopLocation/PLAT4",
            f"{IRI}StopLocation/PLAT5",
            f"{IRI}StopLocation/PLAT6",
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
    (
        "stops/q3.rq",
        "s",
        {
            f"{IRI}StopLocation/STA1",
            f"{IRI}StopLocation/STA2",
            f"{IRI}StopLocation/STA3",
        },
    ),
    (
        "stops/q4.rq",
        "s",
        {
            f"{IRI}StopLocation/STOP1",
            f"{IRI}StopLocation/STOP2",
        },
    ),
    (
        "stops/q5.rq",
        "s",
        {
            f"{IRI}StopLocation/PLAT1",
            f"{IRI}StopLocation/PLAT2",
            f"{IRI}StopLocation/PLAT3",
            f"{IRI}StopLocation/PLAT4",
            f"{IRI}StopLocation/PLAT5",
            f"{IRI}StopLocation/PLAT6",
            f"{IRI}StopLocation/PLAT7",
        },
    ),
    (
        "stops/q6.rq",
        "s",
        {
            f"{IRI}StopLocation/STA1",
            f"{IRI}StopLocation/STA2",
            f"{IRI}StopLocation/STA3",
        },
    ),
    (
        "stops/q7.rq",
        "s",
        {
            f"{IRI}StopLocation/ENT1",
            f"{IRI}StopLocation/ENT2",
            f"{IRI}StopLocation/ENT3",
            f"{IRI}StopLocation/ENT4",
            f"{IRI}StopLocation/ENT5",
            f"{IRI}StopLocation/ENT6",
        },
    ),
    (
        "stops/q8.rq",
        "s",
        {
            f"{IRI}StopLocation/NODE1",
        },
    ),
    (
        "stops/q9.rq",
        "s",
        {
            f"{IRI}StopLocation/BOARD1",
        },
    ),
    (
        "stops/q10.rq",
        "s",
        {
            f"{IRI}StopLocation/STA1",
            f"{IRI}StopLocation/STA3",
        },
    ),
    (
        "stops/q11.rq",
        "s",
        {
            f"{IRI}StopLocation/STA2",
        },
    ),
    (
        "stops/q12.rq",
        "s",
        {
            f"{IRI}StopLocation/PLAT1",
            f"{IRI}StopLocation/PLAT7",
        },
    ),
    (
        "stops/q13.rq",
        "s",
        {
            f"{IRI}StopLocation/PLAT2",
        },
    ),
    (
        "stops/q14.rq",
        "s",
        {
            f"{IRI}StopLocation/PLAT1",
            f"{IRI}StopLocation/PLAT3",
            f"{IRI}StopLocation/PLAT5",
            f"{IRI}StopLocation/PLAT7",
        },
    ),
    (
        "stops/q15.rq",
        "s",
        {
            f"{IRI}StopLocation/PLAT2",
            f"{IRI}StopLocation/PLAT4",
            f"{IRI}StopLocation/PLAT6",
        },
    ),
    (
        "stops/q16.rq",
        "s",
        {
            f"{IRI}StopLocation/ENT1",
            f"{IRI}StopLocation/ENT3",
            f"{IRI}StopLocation/ENT5",
        },
    ),
    (
        "stops/q17.rq",
        "s",
        {
            f"{IRI}StopLocation/ENT2",
            f"{IRI}StopLocation/ENT4",
            f"{IRI}StopLocation/ENT6",
        },
    ),
    (
        "stops/q18.rq",
        "s",
        {
            f"{IRI}StopLocation/ENT1",
        },
    ),
    (
        "stops/q19.rq",
        "s",
        {
            f"{IRI}StopLocation/ENT2",
        },
    ),
    (
        "stops/q20.rq",
        "s",
        {
            f"{IRI}StopLocation/PLAT3",
            f"{IRI}StopLocation/PLAT4",
            f"{IRI}StopLocation/PLAT5",
            f"{IRI}StopLocation/PLAT6",
        },
    ),
    (
        "stops/q21.rq",
        "s",
        {
            f"{IRI}StopLocation/PLAT1",
            f"{IRI}StopLocation/PLAT2",
            f"{IRI}StopLocation/PLAT7",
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

def test_preferred_access_points(datastore):

    results = run_query(
        SPARQL_PATH / "stops" / "q22.rq"
    )

    actual = {
        (
            binding["p"]["value"],
            binding["access"]["value"],
        )
        for binding in results["results"]["bindings"]
    }

    expected = {
        (f"{IRI}StopLocation/PLAT3", f"{IRI}StopLocation/ENT1"),
        (f"{IRI}StopLocation/PLAT3", f"{IRI}StopLocation/ENT3"),
        (f"{IRI}StopLocation/PLAT3", f"{IRI}StopLocation/ENT5"),

        (f"{IRI}StopLocation/PLAT4", f"{IRI}StopLocation/ENT2"),
        (f"{IRI}StopLocation/PLAT4", f"{IRI}StopLocation/ENT4"),
        (f"{IRI}StopLocation/PLAT4", f"{IRI}StopLocation/ENT6"),

        (f"{IRI}StopLocation/PLAT5", f"{IRI}StopLocation/ENT1"),
        (f"{IRI}StopLocation/PLAT5", f"{IRI}StopLocation/ENT3"),
        (f"{IRI}StopLocation/PLAT5", f"{IRI}StopLocation/ENT5"),

        (f"{IRI}StopLocation/PLAT6", f"{IRI}StopLocation/ENT2"),
        (f"{IRI}StopLocation/PLAT6", f"{IRI}StopLocation/ENT4"),
        (f"{IRI}StopLocation/PLAT6", f"{IRI}StopLocation/ENT6"),
    }

    assert actual == expected