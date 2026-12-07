import subprocess
from pathlib import Path

import pytest

IMAGE = "obolibrary/robot:v1.9.8"
ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    "profile, ontology, report",
    [
        (
            "RL",
            "/data/artefacts/ontologies/gtfs-rl.owl.ttl",
            "/data/tests/owl-compliance/gtfs-rl-validation-report.txt",
        ),
        (
            "DL",
            "/data/artefacts/ontologies/gtfs.owl.ttl",
            "/data/tests/owl-compliance/gtfs-dl-validation-report.txt",
        ),
    ],
)
@pytest.mark.profile
def test_rl_profile_compliance(profile, ontology, report):

    result = subprocess.run(
        [
            "docker",
            "run",
            "--rm",
            "-v",
            f"{ROOT}:/data",
            "-w",
            "/data",
            IMAGE,
            "robot",
            "validate-profile",
            "--profile",
            profile,
            "--input",
            ontology,
            "--output",
            report,
        ],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, (
        f"ROBOT {profile} validation failed\n"
        f"stdout:\n{result.stdout}\n"
    )

@pytest.mark.parametrize(
    "ontology,report",
    [
        (
            "/data/artefacts/ontologies/gtfs.owl.ttl",
            "/data/tests/owl-compliance/reasoned.owl.ttl",
        ),
    ],
)
@pytest.mark.consistency
def test_dl_consistency(ontology, report):

    result = subprocess.run(
        [
            "docker",
            "run",
            "--rm",
            "-v",
            f"{ROOT}:/data",
            "-w",
            "/data",
            IMAGE,
            "robot",
            "reason",
            "--reasoner",
            "hermit",
            "--input",
            ontology,
            "--output",
            report,
        ],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, (
        "ROBOT consistency check failed\n"
        f"{result.stdout}\n"
    )