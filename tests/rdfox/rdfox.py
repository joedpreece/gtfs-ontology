from pathlib import Path

import requests

project_root = Path(__file__).parent.parent.parent

rdfox_server = "http://localhost:12110"
DATASTORE = "gtfs"

# helper function to raise exception if the REST endpoint returns an
# unexpected status code
def assert_response_ok(response, message):
    if not response.ok:
        raise Exception(
            message + "\nStatus received={}\n{}".format(response.status_code, response.text))


# Delete if it exists
requests.delete(f"{rdfox_server}/datastores/{DATASTORE}")

# Create the data store
response = requests.post(
    rdfox_server + "/datastores/gtfs")
assert_response_ok(response, "Failed to create datastore.")

owl_rl_file = Path(project_root / "artefacts" / "ontologies" / "gtfs-rl.owl.ofn")
west_midlands = Path(project_root / "artefacts" / "graphs" / "west_midlands.nt")
trimet = Path(project_root / "artefacts" / "graphs" / "trimet.nt")
test = Path(project_root / "artefacts" / "graphs" / "test.nt")

agency_rules = Path(project_root / "artefacts" / "datalog" / "agency.dlog")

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