"""Tests for Filter B v2 options (sentence-window premises, mean aggregation) and Youden tuning.

These call the real code paths (no inline re-implementation of the logic).
"""

from __future__ import annotations

from unittest.mock import MagicMock

import pytest

from src.filters.filter_nli import NLIVerifier, aggregate_sentences, sentence_windows
from src.tune_thresholds import find_optimal_threshold


def test_sentence_windows_basic() -> None:
    s = ["A.", "B.", "C.", "D."]
    assert sentence_windows(s, 1) == ["A.", "B.", "C.", "D."]
    assert sentence_windows(s, 2) == ["A. B.", "B. C.", "C. D."]
    assert sentence_windows(s, 3) == ["A. B. C.", "B. C. D."]


def test_sentence_windows_short_and_empty() -> None:
    assert sentence_windows(["A.", "B."], 3) == ["A. B."]
    assert sentence_windows([], 2) == []
    assert sentence_windows(["  ", "A."], 2) == ["A."]


def test_aggregate_sentences() -> None:
    assert aggregate_sentences([0.9, 0.4], "min") == 0.4
    assert aggregate_sentences([0.9, 0.4], "mean") == pytest.approx(0.65)
    assert aggregate_sentences([], "mean") == 0.0
    with pytest.raises(ValueError):
        aggregate_sentences([0.5], "max")


def test_invalid_options_raise() -> None:
    with pytest.raises(ValueError):
        NLIVerifier(premise_mode="paragraph")
    with pytest.raises(ValueError):
        NLIVerifier(sentence_agg="median")
    with pytest.raises(ValueError):
        NLIVerifier(premise_window=0)


def _mock_verifier(**kw: object) -> NLIVerifier:
    v = NLIVerifier(**kw)  # type: ignore[arg-type]
    v.model = MagicMock()
    v.tokenizer = MagicMock()
    v.tokenizer.encode.return_value = [1, 2, 3]
    return v


def test_score_sentence_window_mean_end_to_end() -> None:
    """Context of 3 sentences -> 2 windows (w=2); answer of 2 sentences -> 4 NLI calls.

    Order is (window, sentence) grouped by sentence: s1:[w1,w2], s2:[w1,w2].
    s1 max = 0.8, s2 max = 0.2 -> mean = 0.5 (min would be 0.2).
    """
    v = _mock_verifier(premise_mode="sentence_window", premise_window=2, sentence_agg="mean")
    captured: list[list[tuple[str, str]]] = []

    def fake_predict(pairs: list[tuple[str, str]]) -> list[float]:
        captured.append(pairs)
        return [0.8, 0.1, 0.2, 0.05]

    v._predict_pairs = fake_predict  # type: ignore[method-assign]
    res = v.score(context="One is here. Two is here. Three is here.", answer="First claim. Second claim.")

    pairs = captured[0]
    assert len(pairs) == 4
    assert pairs[0] == ("One is here. Two is here.", "First claim.")
    assert pairs[1] == ("Two is here. Three is here.", "First claim.")
    assert res.score == pytest.approx(0.5)
    assert res.details["n_chunks"] == 2


def test_score_v1_defaults_use_min() -> None:
    v = _mock_verifier()
    v._premises = MagicMock(return_value=["ctx"])  # type: ignore[method-assign]
    v._predict_pairs = MagicMock(return_value=[0.9, 0.3])  # type: ignore[method-assign]
    res = v.score(context="ctx", answer="First claim. Second claim.")
    assert res.score == pytest.approx(0.3)


def test_f1_objective_degenerates_youden_does_not() -> None:
    """Weak scorer on balanced data: max-F1 picks 'flag everything'; Youden picks a real cut.

    Scores (higher = more supported). Hallucinated (1) slightly lower on average.
    """
    y = [0, 0, 0, 0, 1, 1, 1, 1]
    s = [0.9, 0.8, 0.3, 0.2, 0.7, 0.25, 0.15, 0.1]
    f1_res = find_optimal_threshold(y, s, objective="f1")
    yj_res = find_optimal_threshold(y, s, objective="youden")
    # Flag-everything gives recall 1, precision 0.5, F1 0.667; anything else here is <= that.
    assert f1_res["dev_recall"] == 1.0
    assert yj_res["dev_fpr"] < 1.0
    assert yj_res["dev_objective"] > 0.0


def test_unknown_objective_raises() -> None:
    with pytest.raises(ValueError):
        find_optimal_threshold([0, 1], [0.1, 0.2], objective="accuracy")
