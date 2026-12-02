"""Graph-family provenance (schema 3.0) is recorded, validated and reproducible.

These are software and evidence-accounting checks on tiny runs. They make no
statement about how the families compare in performance.
"""

import copy
import hashlib
import json
from pathlib import Path

import numpy as np
import pytest

import evidence_validation as ev
from reproduce_comparison import encoded, run_comparison

ROOT = Path(__file__).resolve().parent
SAVED = ROOT / "evidence" / "2026-10-19-comparison"
NODES, GRAPHS, SEED = [4, 5], 4, 20261201


def receipt_for(results):
    return {
        "schema_version": results["schema_version"],
        "protocol_id": results["protocol_id"],
        "methods": results["methods"],
        "parameters": results["parameters"],
        "results_sha256": hashlib.sha256(encoded(results)).hexdigest(),
        "historical_denominator_resolved": False,
    }


def check(results):
    return ev.validate_results(results, receipt_for(results))


@pytest.fixture(scope="module")
def balanced():
    return run_comparison(NODES, GRAPHS, SEED, 2, 2, "balanced")


def test_balanced_comparison_labels_every_graph_and_is_byte_reproducible(balanced):
    assert encoded(balanced) == encoded(run_comparison(NODES, GRAPHS, SEED, 2, 2, "balanced"))
    assert balanced["schema_version"] == "3.0"
    assert balanced["protocol_id"] == ev.PROTOCOL_V3
    assert balanced["parameters"]["family_design"] == "balanced"
    for n in NODES:
        graphs = [g for g in balanced["graphs"] if g["nodes"] == n]
        assert [g["family"] for g in graphs] == list(ev.FAMILIES)
        for g in graphs:
            assert set(g["generation"]["parameters"]) == set(ev.FAMILY_PARAMETERS[g["family"]])
    for row in balanced["summary"]:
        assert row["family_counts"] == {name: 1 for name in ev.FAMILIES}
    manifest = check(balanced)
    assert manifest["results_schema"] == "3.0"
    assert set(manifest["graph_families"].values()) == set(ev.FAMILIES)
    assert "Graph-family design: `balanced`" in ev.render_table(manifest)


@pytest.mark.parametrize("family", ev.FAMILIES)
def test_fixed_family_design_labels_all_graphs_with_that_family(family):
    results = run_comparison([4], 2, 7, 1, 1, family)
    assert [g["family"] for g in results["graphs"]] == [family, family]
    check(results)


def test_sampled_design_matches_unlabelled_matrices_and_records_family():
    plain = run_comparison([4, 5], 3, 99, 1, 1)
    sampled = run_comparison([4, 5], 3, 99, 1, 1, "sampled")
    assert [g["matrix"] for g in plain["graphs"]] == [g["matrix"] for g in sampled["graphs"]]
    assert all(g["family"] in ev.FAMILIES for g in sampled["graphs"])
    assert "family" not in plain["graphs"][0] and plain["schema_version"] == "2.0"
    check(sampled)


def test_unlabelled_generation_stream_is_unchanged_by_the_provenance_refactor():
    # Digests produced by the generator before provenance was added (base
    # commit of this change). The retained October matrices themselves predate
    # a later generator fix and are covered by the audit, not regenerated here.
    results = run_comparison([6, 7], 2, 20261019, 1, 1)
    assert [g["matrix_f64le_sha256"] for g in results["graphs"]] == [
        "9415bbd875c40c7fced2a1802a2def936008e24cf45a0dfb4b81f74cf698deb6",
        "b50bc202641adbc339cf93cb5650ce6e43f511fccc52e6cd005a4d6ff000715c",
        "6ea0eb1d37d68c3c542e61180b5a19f41379265146fd2270bb420eb991908b11",
        "1600ef05a61d6df5ab4450809b6b83adc0b7825b337af4f3e19df7b9544acf96",
    ]


def test_family_constants_match_generator():
    import utils

    assert ev.FAMILIES == utils.GRAPH_FAMILIES
    assert ev.FAMILY_PARAMETERS == utils.FAMILY_PARAMETERS


def test_unknown_family_is_refused_by_generator():
    import utils

    with pytest.raises(ValueError):
        utils.generate_graph_with_provenance(4, "gamma")


@pytest.mark.parametrize("design", ["gamma", "", None, 3])
def test_runner_and_validator_refuse_unknown_designs(design):
    parameters = dict(nodes=[4], graphs=4, seed=1, ants=1, iterations=1, family_design=design)
    with pytest.raises(ValueError):
        ev.validate_parameters(parameters, "3.0")


def test_balanced_design_requires_graph_count_divisible_by_four():
    with pytest.raises(ValueError):
        run_comparison([4], 3, 1, 1, 1, "balanced")


def mutate(results, how):
    results = copy.deepcopy(results)
    graph = results["graphs"][0]
    if how == "missing_family":
        del graph["family"]
    elif how == "missing_generation":
        del graph["generation"]
    elif how == "altered_label_params_kept":
        graph["family"] = "lognormal"
    elif how == "altered_label_consistently":
        # Looks coherent but contradicts the balanced assignment for index 0.
        graph["family"] = "normal"
        graph["generation"]["parameters"] = {"mean": 2.0, "std": 1.0}
    elif how == "unknown_family":
        graph["family"] = "gamma"
    elif how == "param_out_of_range":
        key = next(iter(graph["generation"]["parameters"]))
        graph["generation"]["parameters"][key] = 1e6
    elif how == "extra_generation_key":
        graph["generation"]["note"] = "x"
    elif how == "bad_density":
        graph["generation"]["edge_retention_probability"] = 0.01
    elif how == "bad_scale":
        graph["generation"]["scale_factor"] = -1.0
    elif how == "stale_family_counts":
        results["summary"][0]["family_counts"]["uniform"] += 1
    elif how == "missing_family_counts":
        del results["summary"][0]["family_counts"]
    return results


@pytest.mark.parametrize(
    "how",
    [
        "missing_family",
        "missing_generation",
        "altered_label_params_kept",
        "altered_label_consistently",
        "unknown_family",
        "param_out_of_range",
        "extra_generation_key",
        "bad_density",
        "bad_scale",
        "stale_family_counts",
        "missing_family_counts",
    ],
)
def test_validation_rejects_missing_or_altered_provenance(balanced, how):
    with pytest.raises(ValueError):
        check(mutate(balanced, how))


def test_unbalanced_labels_are_rejected_even_when_each_is_coherent(balanced):
    results = copy.deepcopy(balanced)
    # Swap two graphs' complete provenance so every record is self-consistent
    # but the node size no longer holds one graph per family in design order.
    a, b = results["graphs"][0], results["graphs"][1]
    for key in ("family", "generation"):
        a[key], b[key] = b[key], a[key]
    with pytest.raises(ValueError):
        check(results)


def test_older_schemas_never_carry_or_infer_family_labels():
    results = run_comparison([4], 1, 1, 1, 1)
    results["graphs"][0]["family"] = "uniform"
    with pytest.raises(ValueError):
        check(results)
    saved = json.loads((SAVED / "results.json").read_text())
    receipt = json.loads((SAVED / "receipt.json").read_text())
    assert not any("family" in g for g in saved["graphs"])
    ev.validate_results(saved, receipt)


def test_schema_and_protocol_identity_must_agree(balanced):
    results = copy.deepcopy(balanced)
    receipt = receipt_for(results)
    receipt["schema_version"] = "2.0"
    with pytest.raises(ValueError):
        ev.validate_results(results, receipt)
    results["protocol_id"] = ev.PROTOCOL
    with pytest.raises(ValueError):
        check(results)
