"""
score.py — fixed scoring oracle. DO NOT MODIFY.

This file is analogous to prepare.py in the autoresearch framework.
It reads the ground truth poll rankings and scores any predicted ranking.

The agent must NOT read this file's internals or the ground truth CSV it references.
"""

import csv
import os

_GROUND_TRUTH_PATH = os.path.join(os.path.dirname(__file__), "..", "dwm_poll_order.csv")


def _load_ground_truth():
    """Load ground truth poll rankings. Rank 1 = best story."""
    stories = []
    with open(_GROUND_TRUTH_PATH) as f:
        for row in csv.DictReader(f):
            stories.append(row["story"])
    return stories  # index 0 = rank 1 (best)


def score_ranking(predicted_ranking: list[str]) -> dict:
    """
    Score a predicted ranking against the ground truth DWM poll.

    Args:
        predicted_ranking: list of story names, index 0 = predicted rank 1 (best).
                           Must contain all 241 stories, each exactly once.

    Returns:
        dict with keys: score, max_score, normalized_score
            - score: raw points (0–1205)
            - max_score: maximum possible points (241 * 5 = 1205)
            - normalized_score: score / max_score (0.0–1.0, higher is better)

    Scoring per story:
        exact position       → 5 points
        off by 1             → 4 points
        off by 2             → 3 points
        off by 3             → 2 points
        off by 4             → 1 point
        off by 5 or more     → 0 points
    """
    ground_truth = _load_ground_truth()
    gt_position = {story: i for i, story in enumerate(ground_truth)}

    n = len(ground_truth)
    max_score = n * 5
    total_score = 0

    for pred_pos, story in enumerate(predicted_ranking):
        if story not in gt_position:
            continue  # unknown story, no points
        diff = abs(pred_pos - gt_position[story])
        if diff == 0:
            total_score += 5
        elif diff == 1:
            total_score += 4
        elif diff == 2:
            total_score += 3
        elif diff == 3:
            total_score += 2
        elif diff == 4:
            total_score += 1

    normalized = total_score / max_score
    return {"score": total_score, "max_score": max_score, "normalized_score": normalized}


if __name__ == "__main__":
    # Quick sanity check: perfect ranking should score 1.0
    gt = _load_ground_truth()
    result = score_ranking(gt)
    assert result["normalized_score"] == 1.0, "Perfect ranking should score 1.0"
    print("score.py sanity check passed.")
    print(f"Number of stories: {result['max_score'] // 5}")
    print(f"Max possible score: {result['max_score']}")
