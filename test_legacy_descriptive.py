"""Regression tests for the legacy plotting path: descriptive summaries only.

These drive every plotting function on small, real paired data produced by the
repository's own graph generator and comparison routine with explicit seeds.
No mocks are used. Python and NumPy global random states are restored.
"""

import os
import random

os.environ.setdefault("MPLBACKEND", "Agg")

import matplotlib

matplotlib.use("Agg")

import numpy as np
import pandas as pd
import pytest

from utils import compare_methods, generate_random_graphs
import visualization as viz


@pytest.fixture
def seeded_state():
    py_state, np_state = random.getstate(), np.random.get_state()
    random.seed(20261130)
    np.random.seed(20261130)
    try:
        yield
    finally:
        random.setstate(py_state)
        np.random.set_state(np_state)


@pytest.fixture
def paired_df(seeded_state):
    frames = []
    for nodes in (5, 6):
        graphs = generate_random_graphs(3, nodes)
        frames.append(pd.DataFrame(compare_methods(graphs)))
    return pd.concat(frames, ignore_index=True)


def _summary_frame(df):
    return df.groupby("num_nodes").agg(
        {
            "NN_length": ["mean", "std"],
            "basic_aco_length": ["mean", "std"],
            "ai_aco_length": ["mean", "std"],
            "aco_improvement": ["mean", "std"],
            "nn_time": ["mean", "std"],
            "basic_aco_time": ["mean", "std"],
            "ai_aco_time": ["mean", "std"],
        }
    )


def test_every_plotting_function_writes_descriptive_output(tmp_path, paired_df, seeded_state):
    figures = tmp_path / "figs"
    figures.mkdir()
    md = tmp_path / "summary.md"
    viz.plot_path_lengths(paired_df, str(figures), 5, 6, str(md))
    viz.plot_computation_times(paired_df, str(figures), 5, 6, str(md))
    viz.plot_aco_improvement(paired_df, str(figures), 5, 6, str(md))
    viz.plot_path_length_vs_nodes(paired_df, str(figures), 5, 6, str(md))
    viz.plot_statistics_summary(_summary_frame(paired_df), str(figures), str(md))
    viz.plot_anova_results(paired_df, str(figures), 5, 6, str(md))

    names = {p.name for p in figures.iterdir()}
    assert names == {
        "path_lengths_nodes_5_graphs_6.png",
        "computation_times_nodes_5_graphs_6.png",
        "aco_improvement_nodes_5_graphs_6.png",
        "path_length_vs_nodes_nodes_5_graphs_6.png",
        "statistics.png",
        "anova_results_nodes_5_graphs_6.png",
    }
    assert all((figures / n).stat().st_size > 0 for n in names)

    text = md.read_text()
    for heading in (
        "# Path Lengths Summary",
        "# Computation Times Summary",
        "# ACO Improvement Summary",
        "# Path Lengths vs Number of Nodes Summary",
        "# Summary Statistics",
        "# Path Length Distribution Summary",
    ):
        assert heading in text
    lowered = text.lower()
    assert "p-value" not in lowered
    assert "effect size" not in lowered
    assert "nan" not in lowered
    assert "no hypothesis test is applied" in lowered


def test_path_length_plot_does_not_advance_global_numpy_rng(tmp_path, paired_df):
    figures = tmp_path / "figs"
    figures.mkdir()
    md = tmp_path / "summary.md"
    np.random.seed(12345)
    before = np.random.get_state()
    viz.plot_path_length_vs_nodes(paired_df, str(figures), 5, 6, str(md))
    after = np.random.get_state()
    assert before[0] == after[0]
    np.testing.assert_array_equal(before[1], after[1])
    assert before[2:] == after[2:]


def test_path_length_plot_jitter_is_deterministic(tmp_path, paired_df, monkeypatch):
    figures = tmp_path / "figs"
    figures.mkdir()
    md = tmp_path / "summary.md"
    real_close = viz.plt.close
    monkeypatch.setattr(viz.plt, "close", lambda *args, **kwargs: None)
    runs = []
    for _ in range(2):
        viz.plot_path_length_vs_nodes(paired_df, str(figures), 5, 6, str(md))
        runs.append([line.get_xdata().copy() for line in viz.plt.gca().lines])
        real_close("all")
    assert all(np.array_equal(left, right) for left, right in zip(*runs))


def test_single_graph_groups_do_not_leak_nan_into_summary(tmp_path, seeded_state):
    graphs = generate_random_graphs(1, 5) + generate_random_graphs(1, 6)
    df = pd.DataFrame(compare_methods(graphs))
    md = tmp_path / "summary.md"
    viz.plot_statistics_summary(_summary_frame(df), str(tmp_path), str(md))
    text = md.read_text().lower()
    assert "nan" not in text
    assert "n/a" in text


def test_visualization_no_longer_imports_inference_functions():
    assert not hasattr(viz, "ttest_ind")
    assert not hasattr(viz, "f_oneway")
