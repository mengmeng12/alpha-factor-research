"""Convert the first value-weighted daily table in a French 49 CSV ZIP."""
import argparse
import csv
from hashlib import sha256
from io import StringIO
from pathlib import Path
from zipfile import ZipFile

import pandas as pd


def read_returns(text):
    reader = csv.reader(StringIO(text))
    for row in reader:
        if len(row) == 50 and not row[0].strip():
            columns = [c.strip() for c in row[1:]]
            break
    else:
        raise ValueError("Expected the 49-industry CSV header")
    rows = []
    for row in reader:
        if not row or not row[0].strip():
            break
        if len(row) != 50 or len(row[0].strip()) != 8:
            raise ValueError("Expected a daily YYYYMMDD row")
        rows.append(row)
    if not rows or len(set(columns)) != 49:
        raise ValueError("Incomplete daily table")
    panel = pd.DataFrame(rows, columns=["date", *columns]).set_index("date")
    panel.index = pd.to_datetime(panel.index.str.strip(), format="%Y%m%d")
    if panel.index.has_duplicates:
        raise ValueError("Duplicate dates")
    return panel.sort_index().astype(float).replace([-99.99, -999], float("nan")) / 100


def development_panel(returns):
    # Keep the sealed 2018+ period out of every downstream tool.
    sample = returns.loc["1989":"2017"]
    if sample.empty or sample.isna().any().any() or (sample <= -1).any().any():
        raise ValueError("Check dates and gaps before chaining returns")
    return (1 + sample).cumprod()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    with ZipFile(args.archive) as z:
        member, = [name for name in z.namelist() if name.lower().endswith(".csv")]
        panel = development_panel(read_returns(z.read(member).decode("latin-1")))
    folder = Path("data")
    folder.mkdir(exist_ok=True)
    panel.to_csv(folder / "industries.csv", index_label="date")
    digest = sha256(args.archive.read_bytes()).hexdigest()
    (folder / "source.sha256").write_text(f"{digest}  {args.archive.name}\n")
    print(panel.shape, panel.index.min(), panel.index.max(), digest)
