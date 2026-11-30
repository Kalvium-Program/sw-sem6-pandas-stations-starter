"""Load the station list with Pandas and check it before anyone uses it."""
import sys

import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "data/stations.csv"
df = pd.read_csv(path)

print(df)
print()
print(df.dtypes)
print()
print("Unique station IDs:", df["station_id"].nunique(), "of", len(df))
print("Missing capacity:", df["capacity"].isna().sum())
