"""Download the two datasets the exercises read. Run once: python fetch_data.py"""
import urllib.request
import zipfile
from pathlib import Path

data = Path(__file__).parent / "data"

movielens = data / "movielens"
movielens.mkdir(parents=True, exist_ok=True)
zip_path = movielens / "ml-latest-small.zip"
if not (movielens / "ml-latest-small" / "movies.csv").exists():
    urllib.request.urlretrieve("https://files.grouplens.org/datasets/movielens/ml-latest-small.zip", zip_path)
    with zipfile.ZipFile(zip_path) as z:
        z.extractall(movielens)

loghub = data / "loghub"
loghub.mkdir(parents=True, exist_ok=True)
log_path = loghub / "openssh_2k.log"
if not log_path.exists():
    urllib.request.urlretrieve("https://raw.githubusercontent.com/logpai/loghub/master/OpenSSH/OpenSSH_2k.log", log_path)

print("data ready in", data)
