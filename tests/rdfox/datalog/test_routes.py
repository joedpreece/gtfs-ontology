import pytest

from rdfox.conftest import IRI, run_query, SPARQL_PATH

from conftest import pytestmark

pytestmark = pytestmark

TEST_CASES = [
    (
        "routes/q1.rq",
        "r",
        {
            f"{IRI}Route/R_TRAM",
        },
    ),
    (
        "routes/q2.rq",
        "r",
        {
            f"{IRI}Route/R_SUBWAY",
        },
    ),
    (
        "routes/q3.rq",
        "r",
        {
            f"{IRI}Route/R_RAIL",
        },
    ),
    (
        "routes/q4.rq",
        "r",
        {
            f"{IRI}Route/R_BUS",
        },
    ),
    (
        "routes/q5.rq",
        "r",
        {
            f"{IRI}Route/R_FERRY",
        },
    ),
    (
        "routes/q6.rq",
        "r",
        {
            f"{IRI}Route/R_CABLE",
        },
    ),
    (
        "routes/q7.rq",
        "r",
        {
            f"{IRI}Route/R_AERIAL",
        },
    ),
    (
        "routes/q8.rq",
        "r",
        {
            f"{IRI}Route/R_FUNICULAR",
        },
    ),
    (
        "routes/q9.rq",
        "r",
        {
            f"{IRI}Route/R_TROLLEY",
        },
    ),
    (
        "routes/q10.rq",
        "r",
        {
            f"{IRI}Route/R_MONORAIL",
        },
    ),
    (
        "routes/q11.rq",
        "r",
        {
            f"{IRI}Route/R_TRAM",
            f"{IRI}Route/R_BUS",
            f"{IRI}Route/R_FUNICULAR",
            f"{IRI}Route/R_MONORAIL",
        }
    ),
    (
        "routes/q12.rq",
        "r",
        {
            f"{IRI}Route/R_SUBWAY",
            f"{IRI}Route/R_TROLLEY",
            f"{IRI}Route/R_AERIAL",
        },
    ),
    (
        "routes/q13.rq",
        "r",
        {
            f"{IRI}Route/R_RAIL",
            f"{IRI}Route/R_FERRY",
        },
    ),
    (
        "routes/q14.rq",
        "r",
        {
            f"{IRI}Route/R_CABLE",
        },
    ),
    (
        "routes/q15.rq",
        "r",
        {
            f"{IRI}Route/R_TRAM",
            f"{IRI}Route/R_RAIL",
            f"{IRI}Route/R_TROLLEY",
        }
    ),
    (
        "routes/q16.rq",
        "r",
        {
            f"{IRI}Route/R_SUBWAY",
            f"{IRI}Route/R_MONORAIL",
            f"{IRI}Route/R_FUNICULAR",
            f"{IRI}Route/R_AERIAL",
        }
    ),
    (
        "routes/q17.rq",
        "r",
        {
            f"{IRI}Route/R_BUS",
            f"{IRI}Route/R_FERRY",
        }
    ),
    (
        "routes/q18.rq",
        "r",
        {
            f"{IRI}Route/R_CABLE",
        }
    ),
    (
        "routes/q20.rq",
        "r",
        {
            f"{IRI}Route/R_TRAM",
            f"{IRI}Route/R_RAIL",
            f"{IRI}Route/R_FERRY",
            f"{IRI}Route/R_AERIAL",
            f"{IRI}Route/R_TROLLEY",
        }
    ),
    (
        "routes/q21.rq",
        "r",
        {
            f"{IRI}Route/R_SUBWAY",
            f"{IRI}Route/R_BUS",
            f"{IRI}Route/R_CABLE",
            f"{IRI}Route/R_FUNICULAR",
            f"{IRI}Route/R_MONORAIL",
        }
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

def test_agent_coordination(datastore):

    results = run_query(
        SPARQL_PATH / "routes" / "q19.rq"
    )

    actual = {
        (
            binding["route"]["value"],
            binding["agency"]["value"],
        )
        for binding in results["results"]["bindings"]
    }

    expected = {
        (f"{IRI}Route/R_BUS", f"{IRI}Agency/A1"),
        (f"{IRI}Route/R_FERRY", f"{IRI}Agency/A1"),
        (f"{IRI}Route/R_RAIL", f"{IRI}Agency/A1"),
    }

    assert actual == expected