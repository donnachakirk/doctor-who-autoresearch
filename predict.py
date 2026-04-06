"""
predict.py — the file the agent modifies.

This is analogous to train.py in the autoresearch framework.
The agent's goal: modify predict_ranking() to return a story ordering
that maximises normalized_score (higher is better, max 1.0).

Rules:
- Only use data from dwm_stories.csv (chronological_order, story, doctor_number, year).
- Do not read score.py internals or any other file outside this directory.
- Do not import packages outside the standard library.
- The output must be a list of all 241 story names, each appearing exactly once.
- Index 0 = predicted rank 1 (best story), index 240 = predicted rank 241 (worst).
"""

import csv
import random

from score import score_ranking


def load_stories(path="dwm_stories.csv"):
    stories = []
    with open(path) as f:
        for row in csv.DictReader(f):
            stories.append({
                "chronological_order": int(row["chronological_order"]),
                "story": row["story"],
                "doctor_number": int(row["doctor_number"]),
                "year": int(row["year"]),
            })
    return stories


def predict_ranking(stories: list[dict]) -> list[str]:
    """
    Generate a predicted poll ranking.

    Args:
        stories: list of dicts with keys: chronological_order, story, doctor_number, year

    Returns:
        list of story names, index 0 = predicted rank 1 (best story).
        Must contain all 241 stories, each exactly once.

    This is the function the agent should modify.
    """
    # Baseline: random shuffle
    names = [s["story"] for s in stories]
    random.shuffle(names)
    return names


if __name__ == "__main__":
    stories = load_stories()
    ranking = predict_ranking(stories)

    assert len(ranking) == len(stories), f"Expected {len(stories)} stories, got {len(ranking)}"
    assert len(set(ranking)) == len(ranking), "Duplicate stories in ranking"

    result = score_ranking(ranking)
    print(f"score:            {result['score']}")
    print(f"max_score:        {result['max_score']}")
    print(f"normalized_score: {result['normalized_score']:.6f}")
