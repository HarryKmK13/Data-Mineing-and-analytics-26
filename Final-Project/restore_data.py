"""Restore the project's CSVs from single or split gzip files."""
import gzip
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def restore(target):
    target = Path(target)
    if target.exists():
        return target
    archive = target.with_suffix(".csv.gz")
    parts = [archive] if archive.exists() else sorted(target.parent.glob(archive.name + ".part*"))
    if not parts:
        raise FileNotFoundError(f"No archive for {target}")
    with tempfile.TemporaryFile() as stream:
        for part in parts:
            with part.open("rb") as source:
                shutil.copyfileobj(source, stream)
        stream.seek(0)
        with tempfile.TemporaryDirectory(dir=target.parent) as directory:
            temp = Path(directory) / target.name
            with gzip.GzipFile(fileobj=stream, mode="rb") as data, temp.open("wb") as out:
                shutil.copyfileobj(data, out)
            temp.replace(target)
    return target


if __name__ == "__main__":
    for folder in ("raw data", "Clean Data"):
        for archive in sorted((ROOT / folder).glob("*.csv.gz*")):
            if archive.name.endswith((".gz", ".part00")):
                print(restore(archive.with_name(archive.name.split(".gz")[0])))
