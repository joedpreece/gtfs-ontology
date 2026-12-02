from pathlib import Path

import requests

project_root = Path(__file__).parent.parent.parent

RDFOX = "http://localhost:12110"
DATASTORE = "gtfs"

# helper function to raise exception if the REST endpoint returns an
# unexpected status code
def assert_response_ok(response, message):
    if not response.ok:
        raise Exception(
            message + "\nStatus received={}\n{}".format(response.status_code, response.text))


# Delete if it exists
requests.delete(f"{RDFOX}/datastores/{DATASTORE}")

# Create the data store
response = requests.post(
    RDFOX + "/datastores/gtfs")
assert_response_ok(response, "Failed to create datastore.")

owl_rl_file = Path(project_root / "artefacts" / "ontologies" / "gtfs-rl.owl.ofn")
west_midlands = Path(project_root / "artefacts" / "graphs" / "west_midlands.nt")
trimet = Path(project_root / "artefacts" / "graphs" / "trimet.nt")
test = Path(project_root / "artefacts" / "graphs" / "test.nt")

agency_rules = Path(project_root / "artefacts" / "datalog" / "agency.dlog")
stop_rules = Path(project_root / "artefacts" / "datalog" / "stops.dlog")

with open(owl_rl_file, "rb") as f:
    response = requests.patch(
        "http://localhost:12110/datastores/gtfs/content?operation=add-content-update-prefixes",
        data=f,
        # headers={"Content-Type": ""}
    )
    assert_response_ok(response, "Failed to upload ontology.")

with open(test, "rb") as f:
    response = requests.patch(
        "http://localhost:12110/datastores/gtfs/content?operation=add-content",
        data=f,
        # headers={"Content-Type": ""}
    )
    assert_response_ok(response, "Failed to upload West Midlands data.")

with open(agency_rules, "rb") as f:
    response = requests.patch(
        "http://localhost:12110/datastores/gtfs/content?operation=add-content",
        data=f,
    )
    assert_response_ok(response, "Failed to upload agency rules.")

with open(stop_rules, "rb") as f:
    response = requests.patch(
        "http://localhost:12110/datastores/gtfs/content?operation=add-content",
        data=f,
    )
    assert_response_ok(response, "Failed to upload agency rules.")

sparql_text = ("""
PREFIX gtfs: <https://transit.ac.uk/ontologies/gtfs#>

SELECT ?s WHERE {
    ?s a gtfs:ParentlessStopLocation .
}
ORDER BY ?s
""")
response = requests.get(
    url=f"{RDFOX}/datastores/{DATASTORE}/sparql",
    params={"query": sparql_text}
)
assert_response_ok(response, "Failed to run select query.")
print(response.text)