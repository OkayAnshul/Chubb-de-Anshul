from pathlib import Path


# data/ is at the top of the repo, run fetch_data.py first
DATA_ROOT = Path(__file__).resolve().parents[4] / "data/movielens/ml-latest-small"
OUTPUT_ROOT = Path(__file__).resolve().parents[2] / "output"
